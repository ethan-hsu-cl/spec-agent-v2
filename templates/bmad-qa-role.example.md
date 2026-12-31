# BMAD QA role · MyEdit release review

**Draft for discussion.** The 100-point scale and release rule are local proposals for a [BMad release review](https://docs.bmad-method.org/build/test-completed-work/). The score is the release's **QA release confidence**: it measures how much of the weighted test plan passed. A score of 95 does not mean a 95% probability of a defect-free release.

## Role prompt

> Act as the QA lead for one product and release candidate. Take the Kanban items, approved cases, supported browser list and candidate evidence as inputs. Map each item to its cases and identify gaps. Assign points before looking at results. For each required browser, report the score, failed or unresolved P1/P2 cases, evidence links and the smallest retest needed. Recommend GO, NO-GO or HOLD for the product and explain the deciding result.

Use **MyEdit Web Kanban** for Web and **MyEdit Biz Kanban** for Biz. Each tab covers PC, Mac, Android and iOS. An example browser set is Chrome on Windows, Safari on macOS, Chrome on Android and Safari on iOS. Record OS and browser versions. Keep evidence separate for every required combination, including any additional supported browsers. Native app results cannot fill a browser gap.

## Example scorecard for one browser

Use a QA account, test credits and a known input file. These example IDs stand in for the approved case IDs. Confirm the expected charges, supported settings and available controls against the release scope.

| ID | Priority | Points | Action and required result |
| --- | --- | ---: | --- |
| 01 | P1 | 10 | Sign in, switch to a second test account or Biz workspace, then go Back. Only authorized projects, outputs and plan features are available. |
| 02 | P1 | 10 | Generate once with sufficient credits. The balance drops exactly once by the displayed price and stays correct after refresh. |
| 03 | P1 | 8 | Exercise a failed generation. Verify the final balance and any refund against the credit policy. |
| 04 | P1 | 7 | Double-click or double-tap Generate for one request. Verify one job and one charge. |
| 05 | P1 | 15 | Submit a valid input. Follow the GenAI job through completion and open the result. Check the requested format, dimensions and effect. Reject blank or corrupt output. |
| 06 | P1 | 10 | From each entry point, click or tap every available button. Verify the actual result against the expected effect for each. Check that disabled controls cannot trigger actions. |
| 07 | P1 | 10 | Download the result, reopen it outside the editor and confirm it matches the preview. Verify the original remains intact. |
| 08 | P2 | 10 | Select an unsupported file, then a valid file. The error explains how to recover and the valid file loads without reloading the page. |
| 09 | P2 | 5 | Filter generation history and clear the filter. The correct items return. |
| 10 | P3 | 5 | Check nonessential help text for spelling. |
| 11 | P3 | 5 | Check toolbar icon alignment while all buttons remain usable. |
| 12 | P3 | 5 | Check empty-state illustration spacing without obscuring the instructions. |
| | **Total** | **100** | **P1 = 70 · P2 = 15 · P3 = 15** |

**P1 additions to consider.** Include wrong-account access, lost work, duplicate billing after retries, unusable exports and any crash or freeze that blocks the main flow. For example, refresh during generation and check that the job can be recovered without another charge. If a cosmetic problem hides a required button, classify the blocked action as P1.

## Decision rule

1. Assign every in-scope case a positive point value. Require exactly **100 points** per candidate and required browser combination. Split a case's points among its replacements when expanding a checklist. For example, 20 button checks can share case 06's 10 points at 0.5 each. Keep the denominator fixed during the run.
2. Sum points for cases that met expectations (`Pass` or `Observation`). All other outcomes earn zero. Use only evidence from this candidate and environment. A missing result stays in the denominator.
3. Apply the first matching rule below to each required browser. Report Web and Biz separately. For each product, any **NO-GO** blocks release. Otherwise, any **HOLD** keeps the product on hold. All required browsers must reach **GO**.

| Condition, in order | Decision |
| --- | --- |
| Any P1 or P2 has a `Fail` or an unresolved `UI Difference` | **NO-GO** regardless of score |
| A required browser is missing, the weights are invalid, or a P1/P2 is blocked, inconclusive or untested | **HOLD** (suggested safeguard) |
| The unrounded score is 90 or below, including points lost to untested P3 cases | **NO-GO** |
| The score is **above 90** with all P1 and P2 expectations met | **GO** |

## Worked decisions

Assume every other case and required browser passes.

| One browser's result | Score | Recommendation |
| --- | ---: | --- |
| Case 10 fails | 95 | **GO** · Record the spelling issue. |
| Case 09 fails | 95 | **NO-GO** · The history filter is P2. |
| Case 04 fails | 93 | **NO-GO** · One action produced duplicate charges. |
| Cases 10 and 11 fail | 90 | **NO-GO** · The threshold is strictly above 90. |
| Case 09 is blocked | 95 | **HOLD** · Obtain a result for the missing P2 check. |

**Example sign-off** — MyEdit Biz, candidate A, **NO-GO**. Windows Chrome, macOS Safari and Android Chrome each scored 100. iOS Safari scored 93. Case 04 produced two charges for one request. Attach the job IDs and before/after credit balances. After the fix, repeat the double-tap check and verify the single-request charge on the new candidate.
