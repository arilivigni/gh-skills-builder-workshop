# Copilot app Cleared for Takeoff
Repository name: copilot-app-cleared-for-takeoff
Learner copy: skills-copilot-app-cleared-for-takeoff

Illustrative v3.1.1 outline. Resolve placeholders and obtain Gate 1 before using this design. It grants no repository permissions.

## Logistics

- Beginner GitHub Copilot onboarding, **30–60 minutes**, one issue. No deadline, prerequisite exercise or required follow-up.
- Build owner: `<you>` (your authenticated handle or a permitted organization, never `github`, `skills` or another person).
- Planned source: `https://github.com/<you>/copilot-app-cleared-for-takeoff`. Local first, then an empty private target and protected push to `main` in Bootstrap, each separately approved.
- Intended destination: private same-name transfer to `skills`, not an instruction to transfer.
- Candidates: `copilot-app-cleared-for-takeoff`, `copilot-app-team-habits`, `copilot-app-quality-checks`. Recommend the first because it connects onboarding to the flight theme. Confirm the header at Gate 1.
- Copyright holder: `<confirm with author>`. Preserve the Tailspin Toys MIT license and [starter attribution](https://github.com/github-samples/tailspin-toys).

## Outline

### README

**Copilot app Cleared for Takeoff** — It’s your first day at Tailspin Toys. Teach Copilot how the team documents functions, reports checks and reviews work.

Welcome new teammates who can edit and commit Markdown on GitHub. Allow 30–60 minutes. You need a GitHub account with Actions access in the learner copy, not a running app. Use Copy Exercise, then follow one issue from welcome through recap. On start, post Step 1 only; do not seed other issues.

### Step 1 — Document exported functions

**Theory.** Repository instructions give Copilot context for this codebase. A scoped documentation rule makes the team’s expectations clear without forcing comments on every function. See [repository instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions).

**Activity (GitHub UI).** Edit `.github/copilot-instructions.md`. Keep existing guidance and add a section titled `TSDoc for exported functions` requiring TSDoc for new or changed exported TypeScript functions. Commit the change to `main` in your learner copy.

**Transition and troubleshooting.** On a push touching that file, look for the file and `TSDoc for exported functions`. A comment without the heading should fail. Point to the missing heading and file; adding the heading and rule should advance to Step 2.

### Step 2 — Make reports comparable

**Theory.** A reusable skill describes how to carry out a task. A consistent report helps reviewers tell a failed check from one that never ran. See [agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills).

**Activity (GitHub UI).** Edit `.github/skills/quality-checks/SKILL.md` without replacing the frontmatter. Add `Evidence for each check` and specify command, passed/failed/blocked status, evidence, and reasons for failures or blocks. Forbid invented results. Commit to `main`.

**Transition and troubleshooting.** On a push touching that skill file, require the file and `Evidence for each check`. The old instructions alone should fail. Tell learners to put the heading and contract in the existing skill, not the README. A matching heading should advance to Step 3.

### Step 3 — Separate review from implementation

**Theory.** A custom agent defines a role and its boundaries. Writing down those boundaries is useful guidance, not an enforcement mechanism. See [custom agents](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-custom-agents).

**Activity (GitHub UI).** Create `.github/agents/qa.agent.md` with `name` and `description` frontmatter. Include `Report only; do not commit`, request evidence per requirement, ask before changes, and forbid opening PRs. Commit to `main`.

**Transition and troubleshooting.** On a push touching the agent file, check the path and `Report only; do not commit`. A file with only frontmatter should fail. Give the exact path and missing phrase, then expect the recap on correction.

### Review

Recap one convention, one reporting contract and one review role. Ask a teammate to inspect meaning, frontmatter and preserved instructions. As a next step, compare a real report to the contract. No app tests, filtering feature or PR are required.

## File map and grading

Bootstrap saves `.github/exercise-outline.md`, prepares `README.md`, `LICENSE` and `.gitignore`, and writes the three learner steps and `x-review.md` under `.github/steps/`. Keep solutions out of starter files. In `.github/workflows/` use the guarded push startup, three path-filtered steps on `main` and the final recap. Use the toolkit's start, find and finish reusable workflows.

Use `skills/exercise-toolkit/actions/file-exists@v0.9.3` and `skills/action-keyphrase-checker@v1` with each step’s `text-file` and `keyphrase` in the template’s inline `check_step_work`. Show individual results and only advance when both checks succeed. No custom assertions or exceptions.

## Success criteria and risks

Expect exactly one issue and three successful transitions, with useful feedback on missing phrases. Confirm baseline absence before building. Phrase checks can accept nonsense; correctness, YAML validity, preservation, actual Copilot use and future behavior are ungraded. Rehearsal observations must be recorded separately.
