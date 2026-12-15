# Step 1 feedback — illustration, not an Actions run

**No v3.1.1 pass is claimed.** The October 2026 rehearsal used different grading rules. Do not show its results as evidence for this exercise.

| Learner action in the copy | Expected response |
| --- | --- |
| Push an edit to `.github/copilot-instructions.md` on `main` without the required phrase. | The file exists but the phrase is missing. Stay on Step 1. |
| Read the hint. | “Add the heading `TSDoc for exported functions` to `.github/copilot-instructions.md`. Under it, describe which TypeScript functions need documentation. Commit your change to `main`.” |
| Add the heading and a rule for new or changed exported functions, then push again. | The two supported checks should succeed and post Step 2 in the same issue. |

**Ask the room:** Would the heading alone pass? Yes. A reviewer still needs to read the rule. An untouched repository does not itself trigger a path-filtered push.

## Rehearsal record

Use the [pre-stage checklist](../demo-prestage-checklist.md) before collecting real evidence. Record the version, source SHA, copy identity, trigger, one welcome issue, negative change and hint, corrected revision and Step 2 transition privately. State whether startup came from a test push or actual template generation. An observed smoke result does not prove the rest of the exercise.

Show only matching, sanitized evidence. No live test or cleanup on stage.
