# Pack 26 · Interfaces and plugin factories

Meridian Library has several receipt providers. The public call must stay predictable while maintainers add new formats. Bring class methods, ABCs, closures, exception handling and unittest. Use Python or work on paper with the fictional examples only.

## Classes

Each lesson takes about 30 minutes. Predict results on paper, use the lesson timer and finish with your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal, then change and run yourself.

| Lesson | Paper copy | Official reading |
|---|---|---|
| [L076 · Check an interface contract](class_076.html) | [Print](lesson_076_printable.html) | [Runtime-checkable protocols](https://docs.python.org/3.12/library/typing.html#typing.runtime_checkable) |
| [L077 · Trace cooperative methods](class_077.html) | [Print](lesson_077_printable.html) | [Built-in super](https://docs.python.org/3.12/library/functions.html#super) |
| [L078 · Register and build a formatter](class_078.html) | [Print](lesson_078_printable.html) | [Subclass hooks](https://docs.python.org/3.12/reference/datamodel.html#object.__init_subclass__) |

## Choose a small extension point

An abstract base class can provide behavior to related implementations. A protocol lets independent providers satisfy a common caller. A registry connects reviewed names to classes. A factory creates the requested object. State which responsibility each piece serves before combining them.

For a paper review, compare two possible provider methods with a protocol promising an integer parameter and a text result. A provider accepting any object can handle that input range. A provider accepting only a narrower subtype may reject a valid call. Returning a more specific text subtype can be safe, while returning an arbitrary object loses the promise. These rules describe contravariant inputs and covariant results for methods with otherwise compatible signatures. A writable attribute has additional constraints because callers can also assign to it.

Read [ABC registration](https://docs.python.org/3.12/library/abc.html#abc.ABCMeta.register), the [MRO guide](https://docs.python.org/3.12/howto/mro.html) and [metaclass selection](https://docs.python.org/3.12/reference/datamodel.html#determining-the-appropriate-metaclass) for additional examples. Checked Dec 17, 2026. Compare a paper prediction with the actual call sequence before revising a design.

## Work to submit

| Task | Conditions |
|---|---|
| [HW-029 · Receipt chain](hw_029.py) | 30 minutes, open-book |
| [Lab · Meridian formatter factory](lab_week_26.py) | 60–90 minutes, open-book |
| [Quiz · 10 questions, timed and auto-checked](quiz_week_26.html) | Timed, closed-book, one try. Take it after the lab. |

Before the lab, draw the path from a class definition to a later factory call. Review with the [12-card deck](flashcards_week_26.tsv). See [course policies](../../POLICIES.md).
