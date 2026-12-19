# Stage 3 · Professional practice exams

After Pack 21, its lab and quiz, the [ten workshops](README.md) and the [portfolio](project.md), choose a study day with 65 uninterrupted minutes. No fixed exam deadline has been assigned. Keep Sundays and holidays clear.

- [PCPP1-A · Start or print Form A](pcpp1_a.html)
- [PCPP1-B · Start or print Form B](pcpp1_b.html)
- [PCPP1-C · Start or print Form C](pcpp1_c.html)

For extra review, select a section in the [open-book practice bank](drills.html). Match missed item numbers to the corresponding pairs and attempt the second prompt on another day.

## Before the timer · Boundary practice

Allow 15 minutes on a separate study day. Read each case, predict the result and explain it to a peer. Close this guide before starting a form.

1. A dictionary subclass defines __missing__ to return a room's standard fee without inserting it. Trace a missing subscription, a get call with an explicit default and a membership check. Compare the three operations against the [dictionary lookup rules](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict). Explain which forms of access would display a fallback without creating a new room.
2. An event record accepts a temporary start date to calculate a stored weekday. A separate last-viewed timestamp should have no effect on equality. Sketch a dataclass using an InitVar, a derived field with init=False and a field with compare=False. Predict what fields() will list. Review the [dataclass field options](https://docs.python.org/3/library/dataclasses.html#dataclasses.field) and distinguish a constructor input from a stored attribute.
3. Two clients share a public schedule. Its response permits caching for 120 seconds. Assuming no other constraints, compare reusing it at current ages of 45 and 140 seconds. A stale entry may require validation even when the underlying schedule has not changed. Read the [HTTP freshness rule](https://www.rfc-editor.org/rfc/rfc9111.html#section-5.2.2.1) and explain why a status code alone cannot give the freshness lifetime.

## Take one form

This original course simulation uses 45 questions. Work alone, closed-book, without an interpreter, research or AI tools. Assume Python 3.12 unless an item specifies another version. Use one letter per response except where the question explicitly asks for two. For a pair enter both letters together. You can revisit items until time expires or you confirm Finish. Aim for question 15 by minute 22 and question 30 by minute 44.

Keep the tab open. The clock continues while you switch tabs. Reloading loses your work. After locking the paper, save and submit the entire answer file for manual review. For a paper attempt, print the blank form before starting, use a separate timer and include every item ID. There is no automatic transmission or grading.

## Review and readiness

For a missed item, find its timed position in the [subpoint checks](verification.md) and choose a related demonstration. Ask for feedback before the next timed attempt.

Each exact response earns one point. Divide the number correct by 45 and multiply by 100. Use the unrounded result to check readiness. After review, record the percentage under PCPP1 timed practice on the [Study Desk](../../dashboard/index.html#results) with the exact form ID. The course target is 41/45 or higher on each of three distinct timed forms. A repeat of one form counts once. An individual practice score cannot establish readiness on its own. Revisit missed concepts with new examples under [course policy](../../POLICIES.md).

| Items | Review area | Practice |
|---|---|---|
| 1–7 | Object behavior | W1 |
| 8–12 | Class creation and failures | W2 |
| 13–21 | Data and resource management | W3–5 |
| 22–26 | Text and templating | W6 |
| 27–33 | Conventions and maintenance | W7 |
| 34–40 | Services, databases and logging | W8–9 |
| 41–45 | Collaborative engineering | W10 |

The [PCPP1-32-102 overview](https://pythoninstitute.org/pcpp1) lists 45 questions, 65 minutes and a 72% passing score. Its FAQ advises confirming timing before booking. The [exam syllabus](https://pythoninstitute.org/pcpp1-exam-syllabus) describes 33 objectives across seven sections. References checked Dec 17, 2026. These exercises use course scoring and text responses. Official delivery includes other item types. This independent course grants no credential.
