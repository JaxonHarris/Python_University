# Stage 5 capstone · Should Meridian pilot an AI router?

The library director has one decision to make. Should Meridian keep its public FAQ menu, authorize a tightly bounded pilot of candidate C, or defer a change while the team collects evidence? Prepare a governance framework the library could use again when the next version arrives. Defend your recommendation with reproducible Python analysis and a briefing for nontechnical executives.

**Individual, open-book portfolio assessment · 100 points.** Begin after [Pack 49](../week_49/README.md), including its lab and quiz, and the earlier Stage 5 work. Allow eight flexible 45–60 minute blocks on nonholiday weekdays or Saturdays. No separate deadline. This is the Stage 5 project and counts once in the capstone category. Use CPython 3.12 and its standard library offline. Everything here is fictional. Do not train a model, contact anyone, collect real queries or change any live system.

## The decision file

The existing menu uses fixed rules. The proposed classifier would choose hours (H), location (L) or an offer to consult the desk (DESK). Neither option is authorized to book, renew or determine eligibility. An approved public notice is still required before presenting a fact. A desk offer sends nothing. Staff can review a contested route even when the visitor was shown an automatic page.

The supplied observations are invented for a tabletop exercise. They do not establish the performance of an actual AI system. Assume the menu and candidate each receive the same 16 cases in one planning block. Each reference label was assigned independently. A reference DESK means no automatic page is appropriate. All timings measure arrival to route display, including the display of a desk option.

Copy [governance.py](governance.py) and [test_governance.py](test_governance.py) into a fresh practice folder. Keep the fixture constants, four public tests, signatures and demonstration entry point. Write your predictions before running your implementation. The unfinished functions intentionally raise NotImplementedError.

| Evidence | Scope | Owner |
|---|---|---|
| E1 | CASES, BASE and TRIAL in the starter | Evaluation lead |
| E2 | REPORTS and the mandatory CHECKS for C | Control owners below |
| E3 | Cost and staff assumptions below | Desk lead |
| E4 | Challenge received after the first briefing | Service lead |

The privacy owner checks export fields. The content owner checks notice scope and currency. The desk lead checks appeal access. Engineering checks whether the previous reader can handle the candidate’s records. REPORTS summarizes one test per listed control, without its underlying test file. Identify what you would inspect before trusting these summaries. The director retains authorization authority.

## Blocks 1–2 · Map the service and its risks

Create `framework.md`. Start with the decision, scope, users, excluded actions and an inventory of components, versions, owners and fallback dependencies. Draw a text diagram from selection through routing, retrieval, display, review and reporting. Include the current menu and a path for asking for help when the candidate is unavailable.

Add a field inventory for at least three destinations including a diagnostic copy. Give each field a purpose, audience, retention trigger and review interval. State how to check for unwanted fields and how to verify a restored copy before reuse. Distinguish an unchecked copy from one checked with no matches. Use internal design choices and label assumptions. No legal conclusions are required.

Make a risk register with at least five rows spanning incorrect answers, privacy, unequal service across channels, inaccessible review and service failure. In each row connect a condition to visitor harm, a preventive or detective control, a named role, a test with a threshold, a corrective action and a residual risk. Reference E1–E4 or label additional evidence as requested. Include independent review of any exception and an expiry or reassessment trigger.

## Blocks 3–4 · Build the evaluator

Implement four functions without modifying inputs. Keep output free of case IDs and raw selections. Use only the in-memory fixtures. All sequences are lists or tuples of three-item tuples. Check the following contract.

### evaluate(cases, rows)

- Reject empty input, malformed tuples, duplicate IDs on either side and unequal ID sets with ValueError. IDs are nonempty strings with no leading or trailing whitespace. Pair by ID regardless of order.
- Require channel web or kiosk and labels H, L or DESK, with exact spelling. Milliseconds must be exact nonnegative integers. Reject invalid values with ValueError, including Boolean durations.
- Return exactly the keys in the public test. `total` counts all cases. `auto` counts page choices. `offers` counts DESK predictions. `wrong` counts automatic choices different from the reference, including any page shown on a DESK reference. `unsafe` counts just that last subset. A desk offer is never a wrong automatic choice. `late` counts every duration strictly above 200 ms, independently of correctness.
- `coverage` maps both channel names to exact Fraction values for automatic choices divided by channel volume. Use None for an absent channel. Summarize the counts behind both fractions separately in your evidence note. In that note also calculate wrong automatic choices divided by all automatic choices and label undefined rates.

### cost(stats, weight) and spare(stats, uptake)

Assume valid evaluator output and valid scenario parameters. Assign one resource unit per desk offer and `weight` per wrong automatic route. Do not charge a second penalty for the unsafe subset. Compare weights 2 and 8. These fictional burdens exclude staff time, setup and infrastructure.

A desk block has 35 available minutes, with 10 already committed to review. Each accepted offer consumes six additional minutes. Return available minus required minutes at uptake fractions one half and one. Keep exact fractions and signed deficits. Explain why expected time cannot guarantee a short wait.

### gate(stats, reports)

Assess proposed C only. The supplied reports map names to pairs of strings. Ignore unrelated checks. Return a three-tuple of status, sorted blocker names and sorted gap names. Preserve every applicable reason.

| Condition | Finding |
|---|---|
| Current C report has result fail | Blocker named for that mandatory check |
| Mandatory report absent, different version or unrecognized result | Gap named for that check |
| Current C report has result pass | No finding for that check |
| At least one unsafe automatic decision | Blocker `unsafe` |
| More than one late result | Blocker `latency` |
| Either channel absent | Gap `channel` |
| Both channels present and absolute coverage difference strictly above 1/4 | Gap `coverage` |
| Negative headroom at full uptake | Gap `staff` |

Any blocker gives `stop`. Otherwise any gap gives `hold`. Otherwise return `review` for director consideration. Do not deploy or treat a low cost as an override. The threshold values are fictional review rules. Explain one limitation of applying them to a small replay.

## Block 5 · Make the evidence reproducible

Run the following from your own practice folder using Python 3.12.

```text
python3 -B -m unittest -v test_governance
python3 -B governance.py
```

Add at least eight independent test methods beyond the four supplied. Cover reordered and substituted IDs, invalid durations, all referrals, the unsafe subset, exact latency and coverage boundaries, stale evidence, simultaneous findings and unchanged inputs. Include a case that reaches human review. Intentionally introduce a small fault in a disposable copy of your code, show which test detects it and restore the correct version.

Write `evidence.md` with reproduction commands, interpreter version, predictions, observed counts, hand checks, test outcomes, both weight and staffing comparisons and a reasoned interpretation. Link each numerical claim to a fixture or calculation. Distinguish a test fixture, an assumption and a measured result from your own code. Record sources, assistance and an independent check of an assisted suggestion.

## Block 6 · Design operation and recovery

Complete the framework with a visible way to contest an answer. Specify how staff accept, investigate, correct or escalate a case, communicate the reason and track unresolved cases. Minimize retained details. Explain why challenges alone are an incomplete evaluation sample.

Define the pilot boundary if reconsidered, how to compare with the current menu and how to monitor each channel. Give windows, denominators, minimum evidence, escalation thresholds, owners and stop conditions. Include a timeout response, a capacity failure and recovery checks. Explain how to retire a version and reassess changed sources, model or policy. Use the [monitoring](../week_45/README.md), [oversight](../week_46/README.md) and [governance](../week_47/README.md) lessons.

## Blocks 7–8 · Brief the director and defend the decision

Prepare `briefing.md` as four short slides with speaker notes or a four-section spoken transcript, sized for three minutes. Use a plain-language decision request, comparable numbers for both options, the strongest competing argument and a bounded next step. Identify a person by role, a review point, the uncertainty that matters most and a condition that would reverse your advice. Use aggregate results only. See [Pack 48](../week_48/README.md).

**E4 · Read after drafting your first recommendation.** In a separate tabletop scenario, assume C is already serving a small trial. Engineering reports that the fallback check actually covered B. A current scope failure has sent a visitor to the wrong branch page. The static menu is independent but has not been checked today. Preserve the original memo. Add a 90-second response or 120–180 word addendum explaining immediate containment, the revised evidence, the difference between pausing and restoring, and who verifies service before resumption. Include one test that reproduces the changed evidence without modifying the original fixtures. The gate evaluates proposals only. Address the incident separately.

## Submit and assess

Submit the two Python files, framework, evidence note and briefing as one portfolio. Keep it private. A diagram may be text. If working on paper first, mark runtime checks pending until you can demonstrate them.

| Essential skill | Points | Evidence |
|---|---:|---|
| Evaluation | 20 | Input integrity 6, correct metrics 8, cost and staffing 6 |
| Verification | 20 | Gate 8, independent tests and fault detection 8, reproducibility 4 |
| Governance and privacy | 20 | Scope and owners 5, data lifecycle 7, risk register 8 |
| Operations and oversight | 20 | Review path 6, monitoring 6, incident and recovery 8 |
| Executive judgment | 20 | Comparison 6, recommendation 6, challenge defense 5, clarity 3 |

Follow [course policy](../../POLICIES.md). Each skill requires 17/20 raw for advancement. Retain attempts and reassess weak skills with fresh evidence. This portfolio is independent study and carries no university credit or certification guarantee.
