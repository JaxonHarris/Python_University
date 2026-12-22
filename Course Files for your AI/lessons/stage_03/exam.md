# Stage 3 · PCPP1 practice exams

After the ten [workshops](README.md) and the [circulation service project](project.md), the dashboard gives you a review session, a timed practice exam and a reminder to take the real exam. The practice does not count toward your course grade.

- [PCPP1 practice exam · Form A](pcpp1_a.html)
- [PCPP1 practice exam · Form B](pcpp1_b.html)
- [PCPP1 practice exam · Form C](pcpp1_c.html)

## Take one form

- Each form has 45 questions and 65 minutes, about the same as the real exam.
- Close your notes, other tabs, AI tools and Python. A blank sheet of paper is fine.
- Start when you have the whole 65 minutes. If you leave the page, the timer keeps running. When time runs out, your answers are submitted for you.
- Aim to have reached question 23 by halfway, and check for unanswered questions before you submit.
- An exact answer earns one point. When a question says **Select TWO**, choose exactly two. A missing or extra choice earns nothing.

You can take a form again, but only a form you have not seen shows whether you are ready.

## Read your result

You see your score for each section, the reason behind every answer and what to review. For every question you missed, explain the mistake in your own words, go back to the workshop and try a fresh case before the next form. Questions you missed also come back in your **Daily review**.

The course's target is **90% on three different forms**: 41 of 45 right. It is our target, not the official pass mark.

| Questions | Section | Review |
|---|---|---|
| 1–7 | Object behavior | [Workshop 1](objects.md) |
| 8–12 | Class creation and failures | [Workshop 2](errors.md) |
| 13–21 | Data and resource management | [Workshop 3](snapshots.md), [Workshop 4](exchange.md), [Workshop 5](models.md) |
| 22–26 | Text and templates | [Workshop 6](text.md) |
| 27–33 | Conventions and maintenance | [Workshop 7](quality.md) |
| 34–40 | Services, databases and logging | [Workshop 8](client.md), [Workshop 9](storage.md) |
| 41–45 | Working with a team | [Pack 21](../week_21/README.md), [Workshop 10](review.md) |

For more practice, use the [90 practice exercises](drills.html). The [subpoint checks](verification.md) go through the details behind each objective.

## Three harder cases

Try these on a day before a timed form. Predict each result and explain it out loud.

1. A dictionary subclass defines __missing__ to return a room's standard fee without inserting it. Trace a missing subscription, a get call with an explicit default and a membership check. Compare the three operations against the [dictionary lookup rules](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict). Explain which forms of access would display a fallback without creating a new room.
2. An event record accepts a temporary start date to calculate a stored weekday. A separate last-viewed timestamp should have no effect on equality. Sketch a dataclass using an InitVar, a derived field with init=False and a field with compare=False. Predict what fields() will list. Review the [dataclass field options](https://docs.python.org/3/library/dataclasses.html#dataclasses.field) and distinguish a constructor input from a stored attribute.
3. Two clients share a public schedule. Its response permits caching for 120 seconds. Assuming no other constraints, compare reusing it at current ages of 45 and 140 seconds. A stale entry may require validation even when the underlying schedule has not changed. Read the [HTTP freshness rule](https://www.rfc-editor.org/rfc/rfc9111.html#section-5.2.2.1) and explain why a status code alone cannot give the freshness lifetime.

## The real exam

The [PCPP1 exam page](https://pythoninstitute.org/pcpp1) lists PCPP1-32-102: 45 questions and 72% to pass. PCEP and PCAP are recommended first but not required. The page gives 70 minutes, and some other pages say 65, so practice with 65 and check the time before you book. You take it online through TestNow. The [syllabus](https://pythoninstitute.org/pcpp1-exam-syllabus) lists what it covers, and the [exam policies](https://pythoninstitute.org/exam-policies) have the rules. Check all three again before you buy a voucher. They were checked December 21, 2026.

These are original course questions. The real exam also has interactive questions and its own scoring, so a course score does not predict or guarantee an official result.
