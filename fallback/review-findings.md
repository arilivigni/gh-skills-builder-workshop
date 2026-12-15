# Report-only review worksheet — not a sign-off

The earlier custom-grader rehearsal does not validate v3.1.1. Use these questions if the live review times out. They are not findings about a particular build.

| Priority | What to inspect |
| --- | --- |
| Blocking | Could the source run learner workflows? Could Step 0 create extra issues? Does any starter already satisfy a check, or can a failed check advance the issue? |
| Important | As a new teammate, can I find the right file, make the change, trigger the workflow and recover from the hint? Are headings, links and examples accessible? |
| Advisory | Could a shorter example make a correct instruction easier to scan? |

For actual findings record revision, location, observed evidence, impact, untested risks and suggested fix. Check the meaning and frontmatter manually. Report no findings if appropriate. Do not invent a defect or claim testing occurred.

Approve one specific fix through Bootstrap, inspect the diff and checks, accept the fix round and re-review. Stop after two unsuccessful rounds and escalate. Gate 3 needs real evidence and no outstanding blockers. If there is no reviewed build, discuss the readiness prompt without executing it.
