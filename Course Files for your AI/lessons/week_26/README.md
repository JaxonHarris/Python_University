# Pack 26 · Interfaces and plugin factories

Meridian Library has several receipt providers. The public call must stay predictable while maintainers add new formats. Bring class methods, ABCs, closures, exception handling and unittest. Use Python 3.12 or work on paper with the fictional examples only.

## Classes

Each session runs 8:30–9:00 p.m. CT for 30 minutes. Predict results on paper, use the lesson timer and save your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal or save as a `.py` file.

| 2027 | Lesson | Paper copy | Official reading |
|---|---|---|---|
| Wed Apr 7 | [L076 · Check an interface contract](class_076.html) | [Print](lesson_076_printable.html) | [Runtime-checkable protocols](https://docs.python.org/3.12/library/typing.html#typing.runtime_checkable) |
| Thu Apr 8 | [L077 · Trace cooperative methods](class_077.html) | [Print](lesson_077_printable.html) | [Built-in super](https://docs.python.org/3.12/library/functions.html#super) |
| Fri Apr 9 | [L078 · Register and build a formatter](class_078.html) | [Print](lesson_078_printable.html) | [Subclass hooks](https://docs.python.org/3.12/reference/datamodel.html#object.__init_subclass__) |

## Choose a small extension point

An abstract base class can provide behavior to related implementations. A protocol lets independent providers satisfy a common caller. A registry connects reviewed names to classes. A factory creates the requested object. State which responsibility each piece serves before combining them.

For a paper review, compare two possible provider methods with a protocol promising an integer parameter and a text result. A provider accepting any object can handle that input range. A provider accepting only a narrower subtype may reject a valid call. Returning a more specific text subtype can be safe, while returning an arbitrary object loses the promise. These rules describe contravariant inputs and covariant results for methods with otherwise compatible signatures. A writable attribute has additional constraints because callers can also assign to it.

Read [ABC registration](https://docs.python.org/3.12/library/abc.html#abc.ABCMeta.register), the [MRO guide](https://docs.python.org/3.12/howto/mro.html) and [metaclass selection](https://docs.python.org/3.12/reference/datamodel.html#determining-the-appropriate-metaclass) for additional examples. Checked Dec 17, 2026. Compare a paper prediction with the actual call sequence before revising a design.

## Work to submit

| When | Task | Conditions |
|---|---|---|
| Mon Apr 12 by 11:59 p.m. CT | [HW-029 · Receipt chain](hw_029.py) | 30 minutes, open-book |
| Sat Jun 26 | [Lab · Meridian formatter factory](lab_week_26.py) | Flexible 60–90 minutes, open-book |
| Sat Jun 26 after the lab | [Quiz · 10 questions, timed and auto-checked](quiz_week_26.html) ([paper copy](quiz_week_26.md)) | 30 minutes, timed, closed-book |

Sundays are clear. Before the lab, draw the path from a class definition to a later factory call. Use the [12-card deck](flashcards_week_26.tsv) or [study desk](../../dashboard/index.html#review). See [course policies](../../POLICIES.md).
