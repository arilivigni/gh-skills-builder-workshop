# Run of show: an idea to a small GitHub Skills exercise in 60 minutes

**Format:** presenter-led live walkthrough, not a full participant lab. Participants can follow the prompts later; do not wait for every attendee to install or build.
**Plugin:** [gh-skills-builder](https://gh.io/gh-skills-builder): one `@github-skills-orchestrator` agent and five skills.
**Prepare with:** the [pre-stage checklist](demo-prestage-checklist.md). On stage, this file is all you need.

## How to use this document

This file is the whole show: talk track, slide changes, prompts, and fallbacks, in presenting order. You don't need presenter view or any other file on stage.

- **🖥️ Purple banners** tell you which slide to put on screen, when, and whether to switch to the Copilot app.
- **The quoted block under each banner is the source for that slide's speaker notes.** Follow **SAY** (talk track), **DO** (what to click, paste, or check), and **CLOCK** (hard stops). Use the presenter Bento deck for this revision; check PowerPoint parity before presenting from it.
- **Everything you paste or run is in a code block.** On GitHub, hover the block and click its copy button. Replace any `<placeholder>` before you send.
- **"More detail" sections** are collapsed preparation notes. They are not in the deck notes.
- **To change the speaker notes, edit them here**, then run `python3 build/sync-notes.py` to copy them into both decks. Don't edit notes in PowerPoint; the next sync overwrites them. See [build/README.md](build/README.md).

## The smaller scenario

Build *Copilot app Cleared for Takeoff* (working title), a **30–60-minute learner exercise** with **three steps in one issue**. The 60-minute presenter walkthrough shows how to author it, not a timed learner run. The scenario comes from the [Dev Days Copilot app lab](https://github-samples.github.io/copilot-workshops/real-world-development/app/).

A new Tailspin Toys teammate prepares Copilot to work consistently in the repository: add one repository instruction, customize one reusable skill, and create one report-only QA agent. Tailspin provides context, not an application feature to implement.

- **Working title:** *Copilot app Cleared for Takeoff*. This is the rehearsed default; the room can vote for another at Gate 1.
- **Default repository:** `copilot-app-cleared-for-takeoff`
- **Learner copy:** `skills-copilot-app-cleared-for-takeoff`

| Learner step | Artifact | Required phrase in that file |
| --- | --- | --- |
| 1. Add a TypeScript documentation convention | `.github/copilot-instructions.md` | `TSDoc for exported functions` |
| 2. Make quality reporting consistent | `.github/skills/quality-checks/SKILL.md` | `Evidence for each check` |
| 3. Define a report-only QA agent | `.github/agents/qa.agent.md` | `Report only; do not commit` |

Grade the file and phrase, not the quality of the policy. People review meaning, preserved instructions, frontmatter and examples. Neither check proves a learner invoked Copilot or that a model will follow instructions. No filtering feature, app installation, database, browser tooling, or feature merge is required.

**Demonstrate:** the one orchestrator agent, all four phase skills, the approval gates, one review/fix/re-review loop, and the publish authorization boundary. **Show but do not run** the fifth skill, `/github-skills-orchestrate`, during the recap. Filtering, local modes, Agent Merge, and MCP are brief extensions, not additional live demos. The browser canvas preview in Prompt 3a is optional and stays within the review time box.

**Success at minute 60:** the audience has seen the full builder lifecycle, the outline-to-repo hand-off, observable learner validation and feedback, and explicit human approvals. The live build is not represented as publicly released or fully tested unless evidence supports it.

## Agenda and hard stops

Content ends at **0:45**. The **0:45–0:50 flex buffer** absorbs overruns; if it is not needed, open Q&A early. **Q&A from 0:50 is protected.** The decks have 14 presented slides; slide 15 is a hidden backup.

| Time | Min | Segment | On screen | Hard stop / fallback |
| --- | --- | --- | --- | --- |
| 0:00–0:06 | 6 | Stage: plugin, install, scenario, agent and skills | Slides 1–8 | Install demo 60 seconds at most, or skip it. |
| 0:06–0:12 | 6 | Phase I: outline and Gate 1 | Slide 9, then quick chat | **0:12:** saved `fallback/exercise-outline.md`. |
| 0:12–0:16 | 4 | Hand-off Authorization and project session | Stay on slide 9; quick chat | **0:16:** rehearsal project at `00-idea`. |
| 0:16–0:27 | 11 | Phase II: Bootstrap and a saved or illustrative feedback loop | Slide 10, then project session | **0:19:** stop waiting; use rehearsal `02-bootstrapped`. |
| 0:27–0:35 | 8 | Phase III: report-only review and one approved fix | Slide 11, then project session | **0:30:** saved review. **0:35:** no more rounds. |
| 0:35–0:41 | 6 | Phase IV: readiness, no publication | Slide 12, then project session | **0:38:** saved readiness report. |
| 0:41–0:45 | 4 | Recap: fifth skill shown, not run | Slide 13 | Content ends at 0:45. |
| 0:45–0:50 | 5 | Flex buffer | Slide 13 or 14 | Absorb overruns; if unused, start Q&A. |
| 0:50–1:00 | 10 | Protected Q&A and plugin link | Slide 14 | Never start another build. |

## Before you start

Finish the [pre-stage checklist](demo-prestage-checklist.md) first. On stage, fill in these placeholders as you reach them:

| Placeholder | Replace with |
| --- | --- |
| `<workshop-repo>` | The **absolute** path of your clone of this repository. A quick chat has no working directory, so a relative path will not work. |
| `<you>` | Your authenticated handle or an explicitly selected, permitted organization. Never `github`, `skills` or another person. |
| `<paste the approved outline artifact>` | The whole outline block returned after Gate 1. |
| `<finding-id>` | The real review finding you choose to fix. |
| `<demo-owner>/<approved-name>` | The exact build target from Gate 1, then the existing **source** in Prompt 4b. |
| `<commit-sha>` | The full local commit ID after inspecting the files and history to push. |

Install the plugin from the Copilot app's Plugins page, or from the CLI:

```bash
copilot plugin install gh-skills-builder@awesome-copilot
```

If the CLI says the marketplace is unknown, register it once, then rerun the install:

```bash
copilot plugin marketplace add github/awesome-copilot
```

Confirm the install:

```bash
copilot plugin list
```

Rehearse with [gh-skills-builder v3.1.1](https://github.com/arilivigni/gh-skills-builder/releases/tag/v3.1.1). Check the installed version and commands, not just the marketplace listing. See the [plugin README](https://github.com/arilivigni/gh-skills-builder#readme) and [installation guide](https://github.com/arilivigni/gh-skills-builder#installation). `@github-skills-orchestrator` is the **agent**; the slash commands are **skills**.

Use **one quick chat** for Prompt 1, Gate 1, and Hand-off Authorization. Then use **one project session** for Prompts 2–4.

| Prompt | Time | Slide | Session | Mode | Model |
| --- | --- | --- | --- | --- | --- |
| 1 + Gate 1 | 0:06–0:12 | 9 | Same quick chat | Interactive | Auto → Intelligence |
| Hand-off Authorization | 0:12–0:16 | 9 (stay) | Same quick chat | Interactive | Same setting |
| 2 + Gate 2 | 0:16–0:27 | 10 | Project session | Interactive | Auto → Balance |
| 3 + optional 3b + Gate 3 | 0:27–0:35 | 11 | Same project session | Interactive | Same setting |
| 4 + 4b | 0:35–0:41 | 12 | Same project session | Interactive | Same setting |
| Whole-loop example | 0:41–0:45 | 13 | Show prompt only | Do not run | Not applicable |
| Flex buffer | 0:45–0:50 | 13–14 | No new prompts | Not applicable | Not applicable |
| Q&A | 0:50–1:00 | 14 | No new build | Not applicable | Not applicable |

Interactive keeps the presenter in the approval loop; it is not a security boundary. Tool permissions and explicit authorization still matter. Rehearse the actual app version and settings, prefer the rehearsed controls if the app labels differ, and do not troubleshoot model routing on stage or promise a particular routed model. Do not use recordings or checkpoint builds from the earlier five-step filtering exercise.

## Approvals at a glance

| Approval | When | What it approves | Side effect |
| --- | --- | --- | --- |
| Gate 1 | 0:06–0:12 | Scope, identity, grading, build owner and intended destination | None |
| **Hand-off Authorization** | 0:12–0:16 | Running `handoff.sh` once | Local starter commit only |
| Bootstrap 2a / 2b | 0:16–0:27 | Approve the named empty private target and protections; separately approve the exact commit | Remote creation, then protected first push |
| Gate 2 | By 0:27 | Accepting the build before review | None |
| Fix round (Prompt 3b) | 0:30–0:35 | One targeted fix for one real finding | Edits in the authoring repo |
| Gate 3 | By 0:35 | Sign off the reviewed revision with no known blockers | None |
| Gate 4 | 0:35–0:41 | Exact transfer or public release in place. Prompt 4b is only a plan. | **Never given on stage** |

## 0:00–0:06 · Set the stage (slides 1–8)

### Slide 1 · Welcome

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 1 of 14** · Turn any idea into a Hands-on GitHub Exercise · 0:00–0:01

<!-- speaker-notes slide=1 -->

> **0:00–0:01 · Slide 1 of 14 · Welcome**
>
> **SAY:** Welcome! I'm Ari LiVigni, Sr. Learning Advocate and Agentic AI Engineer at GitHub. In the next 60 minutes we'll turn one small idea into a self-paced, hands-on GitHub Skills exercise, using the GitHub Copilot app and the gh-skills-builder plugin.
>
> **SAY:** Our three-step exercise is called Copilot app Cleared for Takeoff. A learner would spend 30–60 minutes on it. Today we’ll spend our hour building it, from the first outline through Bootstrap, Review and a publication plan.
>
> **DO:** Before you start talking, have the Copilot app open with a new quick chat ready (Interactive, Auto → Intelligence) and the rehearsal project already added as a fallback.
>
> **CLOCK:** Move to slide 2 within the first minute.

<!-- /speaker-notes -->

### Slide 2 · Flight plan

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 2 of 14** · Our 60-minute flight plan · 0:00–0:01

<!-- speaker-notes slide=2 -->

> **0:00–0:01 · Slide 2 of 14 · Our 60-minute flight plan**
>
> **SAY:** Six minutes to get oriented. Then we outline the exercise, stage Tailspin locally, and let Bootstrap handle the files and the first push. We review the result and plan a release. We recap by 0:45, and Q&A starts by 0:50.
>
> **SAY:** If I switch to rehearsal material, I'll tell you. We'll look at saved evidence or a clearly labeled example rather than run a test on stage.
>
> **DO:** Nothing to paste. Point at each row as you name it; don't read the times aloud.
>
> **CLOCK:** Budget: orientation 0:00–0:06, outline 0:06–0:12, hand-off 0:12–0:16, bootstrap 0:16–0:27, review 0:27–0:35, publish readiness 0:35–0:41, recap 0:41–0:45, flex buffer 0:45–0:50, protected Q&A 0:50–1:00.
>
> **CLOCK:** Hard stops: saved outline at 0:12, rehearsal `00-idea` at 0:16, `02-bootstrapped` at 0:19, saved review at 0:30, no more fix rounds at 0:35, saved readiness at 0:38. If the buffer isn't needed, open Q&A at 0:45.

<!-- /speaker-notes -->

### Slide 3 · What is a plugin?

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 3 of 14** · What is a plugin? · 0:01–0:03

<!-- speaker-notes slide=3 -->

> **0:01–0:03 · Slide 3 of 14 · What is a plugin?**
>
> **SAY:** A plugin is an installable toolkit that adds reusable capabilities to GitHub Copilot. Instead of copying prompts and customization files from repo to repo, you install a bundle once and reuse it.
>
> **SAY:** gh-skills-builder bundles one agent and five skills. The agent, `@github-skills-orchestrator`, coordinates the work and asks for your approval. The skills are reusable workflows the agent loads for each job: outline, bootstrap, review, publish, and one that runs the whole loop.
>
> **SAY:** Two things a plugin is not. It's not a separate AI model; it customizes the Copilot you already use. And skills guide the agent's behavior; they don't guarantee correctness or replace your approvals.
>
> **DO:** Nothing to paste. Point at the agent, then at the skills.
>
> **CLOCK:** Slides 3 and 4 together end by 0:03.

<!-- /speaker-notes -->

<details>
<summary>More detail (not in the deck notes)</summary>

- Other plugins can bundle additional kinds of supported customizations.
- Source: [Awesome Copilot plugins](https://github.com/github/awesome-copilot/blob/main/docs/README.plugins.md).

</details>

### Slide 4 · Install the toolkit

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 4 of 14** · Add the toolkit. Start building. · 0:01–0:03

<!-- speaker-notes slide=4 -->

> **0:01–0:03 · Slide 4 of 14 · Add the toolkit. Start building.**
>
> **SAY:** gh-skills-builder is in the Awesome Copilot marketplace. Find it, review it, install it, and use it. The QR opens the plugin's listing; it doesn't install anything by itself.
>
> **SAY:** Always review an external plugin's source before you install it.
>
> **DO:** Optional: 60 seconds at most, or skip it and leave the QR up. In the Copilot app, open Plugins, find gh-skills-builder, review it, then install and enable it for this session. Or use the CLI:
>
> ```bash
> copilot plugin install gh-skills-builder@awesome-copilot
> ```
>
> **DO:** If the CLI says the marketplace is unknown, register it once, then rerun the install:
>
> ```bash
> copilot plugin marketplace add github/awesome-copilot
> ```
>
> **DO:** Confirm the install. This walkthrough uses gh-skills-builder v3.1.1. Check for one orchestrator agent and all five skills:
>
> ```bash
> copilot plugin list
> ```
>
> **CLOCK:** Leave slide 4 by 0:03. Help attendees with installation after the session, not during it.

<!-- /speaker-notes -->

<details>
<summary>More detail (not in the deck notes)</summary>

- In an interactive CLI session: `/plugin install gh-skills-builder@awesome-copilot`.
- VS Code: search Extensions for `@agentPlugins`, or run **Chat: Plugins** from the Command Palette.
- The marketplace listing pins a source commit. Verify the installed version rather than assuming it tracks `main` or a release tag.
- Sources: [Install a plugin](https://github.com/github/awesome-copilot#install-a-plugin) and the [gh-skills-builder listing](https://awesome-copilot.github.com/plugin/gh-skills-builder/).

</details>

### Slide 5 · Today's scenario

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 5 of 14** · Today's scenario: Tailspin Toys · 0:03–0:04

<!-- speaker-notes slide=5 -->

> **0:03–0:04 · Slide 5 of 14 · Today's scenario: Tailspin Toys**
>
> **SAY:** Tailspin Toys is a real, MIT-licensed sample app. Imagine a new teammate’s first day. We’ll give them three ways to practise the team’s conventions in a single issue.
>
> **SAY:** The learner practices three habits, one graded step each. First, add a TSDoc convention to the repository instructions. Second, give the existing quality-checks skill a consistent, evidence-based report format. Third, create a report-only QA agent.
>
> **SAY:** We're building the learning journey, not coding a Tailspin feature. No filtering, no npm install, no database, no browser tooling.
>
> **SAY:** Working title: Copilot app Cleared for Takeoff. That's the title I rehearsed. In a minute the agent proposes a title and three repository names, and you get to vote on the exercise's identity. If we can't decide in 30 seconds, we keep this one.
>
> **DO:** Nothing to paste. Point at the three habits, then at the working title line.
>
> **CLOCK:** Move on by 0:04.

<!-- /speaker-notes -->

<details>
<summary>More detail (not in the deck notes)</summary>

- Source scenario: the [Dev Days Copilot app lab](https://github-samples.github.io/copilot-workshops/real-world-development/app/). Starter: [github-samples/tailspin-toys](https://github.com/github-samples/tailspin-toys) (MIT).
- We do not copy the Tailspin template. `handoff.sh` imports the app as one MIT starter commit and drops the upstream issue sources and their self-deleting seeding workflow, so Step 0 opens only the exercise issue.
- Prompt 1 asks for repository names explicitly, so it works with the currently indexed plugin release. Learner copies use `skills-<repo>`.

</details>

### Slide 6 · From builder to architect

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 6 of 14** · From builder to architect · 0:04–0:05

<!-- speaker-notes slide=6 -->

> **0:04–0:05 · Slide 6 of 14 · From builder to architect**
>
> **SAY:** Quick show of hands: who teaches, onboards contributors, runs events, or trains teams? Keep it to 10 seconds, and skip it if you're behind.
>
> **SAY:** Whichever you are, the pattern is the same. The agent does the heavy lifting: it drafts the step content, scaffolds the repository files, and wires up validation and feedback. You keep the human decisions: you set the learner outcomes, approve the outline and the fixes, and authorize publication.
>
> **SAY:** Your role shifts from builder to architect and reviewer, but you're still responsible for the result. Today's learner is a new Tailspin teammate, learning the team's Copilot conventions.
>
> **DO:** Nothing to paste. Raise your own hand to prompt the room.
>
> **CLOCK:** Move on by 0:05.

<!-- /speaker-notes -->

### Slide 7 · One agent, five skills

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 7 of 14** · One agent. Five skills. · 0:05–0:06

<!-- speaker-notes slide=7 -->

> **0:05–0:06 · Slide 7 of 14 · One agent. Five skills.**
>
> **SAY:** One agent, five skills. Four of the skills each own one phase: outline, bootstrap, review, and publish. The fifth, orchestrate, runs those four in order and stops at every approval.
>
> **SAY:** Skills are workflows the agent loads, not five more agents. You choose `@github-skills-orchestrator`, then either call one phase skill with its slash command, or let the orchestrate skill run the whole loop.
>
> **SAY:** Today I'll call the four phase skills one at a time, so you can see each phase. At the end I'll show the orchestrate prompt without running it.
>
> **DO:** Nothing to paste. Point at the agent, then the four phase skills, then orchestrate.
>
> **CLOCK:** Slides 7 and 8 together end by 0:06.

<!-- /speaker-notes -->

### Slide 8 · From idea to exercise

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 8 of 14** · From idea to exercise. · 0:05–0:06

<!-- speaker-notes slide=8 -->

> **0:05–0:06 · Slide 8 of 14 · From idea to exercise.**
>
> **SAY:** Gate 1 approves the design. During Bootstrap we decide separately about creating a remote and pushing. Gate 2 accepts the build for review. At Gate 3 we sign off only when no blockers remain. Gate 4 would authorize a particular release or transfer. We stop before it.
>
> **SAY:** These gates are instructions the agent follows, not a permission system. That's why I'll say every approval out loud and check what the agent did.
>
> **DO:** Nothing to paste. Advance to slide 9. We start with only an idea, in a quick chat: no repo yet.
>
> **CLOCK:** It's minute 6. Start Prompt 1 by 0:06.

<!-- /speaker-notes -->

## 0:06–0:16 · Phase I: outline, Gate 1, and hand-off (slide 9)

### Outline and Gate 1

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 9 of 14** · Outline: decide what success looks like · 0:06–0:12 · then switch to the Copilot app quick chat

<!-- speaker-notes slide=9 -->

> **0:06–0:12 · Slide 9 of 14 · Outline: decide what success looks like**
>
> **SAY:** Phase I is the outline. We start with only an idea and decide three things: the outcome, the exercise's identity, meaning its title and repository name, and, for every graded step, what a workflow can actually check.
>
> **DO:** **SCREEN → Copilot app.** New quick chat: Interactive, Auto → Intelligence. Paste Prompt 1:
>
> ```text
> @github-skills-orchestrator Use /github-skills-outline to design a
> 30–60-minute GitHub Skills exercise for a new Tailspin Toys teammate.
> Use your bundled interview and outline template. Ask numbered questions
> with recommended answers for unresolved choices. No external interview
> skill is needed. Use one issue, an easy first win and at most five steps;
> for this workshop use exactly three. Ask about the build owner, destination,
> private local-first setup and copyright holder. Do not check availability,
> write files or create anything.
>
> Keep exactly three graded learner steps:
> 1. Add a clearly delimited workshop section to .github/copilot-instructions.md
>    requiring TSDoc for new or changed exported TypeScript functions. Preserve
>    existing instructions.
> 2. Customize .github/skills/quality-checks/SKILL.md so reports include
>    command, passed/failed/blocked status, evidence, and reasons for failed or
>    blocked checks. Preserve frontmatter. Never invent command results.
> 3. Create .github/agents/qa.agent.md with name and description frontmatter. It
>    reports requirements with evidence, asks before implementation changes, and
>    never commits or opens PRs.
>
> For each step include meaningful Theory, references, an Activity ending
> in a push to main touching its file, and recovery advice. Teach these
> literal phrases in order and name the expected file and phrase in feedback:
> 1. TSDoc for exported functions
> 2. Evidence for each check
> 3. Report only; do not commit
> Grade only file presence and its required phrase using supported actions.
> Mark meaning, preservation, frontmatter and behavior ungraded for human
> review. No custom graders or exceptions. Include fail and pass examples.
>
> This is a small slice of the Dev Days Copilot app scenario, not a conversion
> of the full lab. Do not add filtering, application changes, dependency
> installation, database setup, browser tests, feature PR/merge requirements, or
> extra graded steps. Mention Agent Merge, MCP, and canvases only as optional
> next steps.
>
> Propose a title and three lowercase-hyphenated repository names containing
> copilot-app, without a skills- prefix. Recommend one.
>
> We are in a quick chat with no repository. After I approve the identity and
> outline, return the complete standalone exercise-outline.md content in one
> Markdown code block. Start with # <approved title>, then Repository name:
> <approved name>, then Learner copy: skills-<approved name>. Do not claim a
> file has been saved.
> ```
>
> **SAY:** While it generates: every step gets a short Theory block, one Activity, success criteria, a validation signal the repository can observe, and useful feedback for when the learner gets it wrong.
>
> **SAY:** The interview is built in. The quality skill already exists. What would a file check tell us? Almost nothing. We’ll check for a new heading and ask a person to read the report format underneath it.
>
> **SAY:** Actions can find a phrase in a file. It can't tell us if the rule is useful, which app mode the learner chose or how the model will behave.
>
> **DO:** Vote on the title and three candidate names for at most 30 seconds. Default to `copilot-app-cleared-for-takeoff`, learner copy `skills-copilot-app-cleared-for-takeoff`. Replace `<you>` with your handle or permitted organization, not another person, `github` or `skills`. Adjust the name and intended destination if needed before sending Gate 1:
>
> ```text
> Approved. Use "Copilot app Cleared for Takeoff" and repository name
> copilot-app-cleared-for-takeoff. I approve the three steps and their file
> and phrase checks, build owner <you>, local-first design and intended
> private same-name transfer to skills. This grants no remote permissions.
> Return the complete outline artifact in one Markdown code block,
> including the title, Repository name, and Learner copy header. Do not create a
> repository or claim to have saved a file.
> ```
>
> **SAY:** Gate 1 approves the design, the name, who will build it, and where it might go. It creates nothing. Our authoring account isn’t the future destination.
>
> **DO:** Check that the returned block starts with the approved title, then `Repository name:`, then `Learner copy:`. Copy the whole block. It isn't saved anywhere yet; you'll paste it into the project session.
>
> **CLOCK:** Hard stop 0:12. If needed, open `fallback/exercise-outline.md`. Label the included example as illustrative. Fill in the owner and license details, match the identity, and obtain Gate 1 before using it.

<!-- /speaker-notes -->

### Hand-off Authorization

> [!IMPORTANT]
> 🖥️ **STAY ON SLIDE 9** · Hand-off Authorization · 0:12–0:16 · the screen stays on the same quick chat

<!-- speaker-notes slide=9 -->

> **0:12–0:16 · Still slide 9 · Hand-off Authorization**
>
> **SAY:** Hand-off Authorization lets the agent stage Tailspin locally once. Both command forms download the starter and write a local commit. Neither creates a GitHub repository or pushes.
>
> **DO:** **STAY on slide 9; the screen stays on the Copilot app.** In the same quick chat, replace `<workshop-repo>` with the absolute path of your clone of this workshop repo (a quick chat has no working directory), `<you>` with the demo owner, and the repository name if the room chose another. Then send:
>
> ```text
> Hand-off Authorization: I authorize running this existing workshop script once
> to import the Tailspin starter and commit it locally. Do not create a
> GitHub repository, configure a remote, push or publish.
>
> "<workshop-repo>/handoff.sh" "<you>" "<approved-name>"
>
> Show the output and local folder path. Do not create other repositories or
> files beyond the script's work.
> ```
>
> **DO:** Inspect the command permission request, then approve it out loud. Not every configuration shows one.
>
> **SAY:** The helper keeps the MIT license and removes upstream issue seeding, triage and CODEOWNERS. Step 0 should open just the exercise issue. The owner is a suggestion for Bootstrap, not authorization.
>
> **DO:** If the chat can't run commands, run the same authorized command in a terminal, with the same replacements:
>
> ```bash
> "<workshop-repo>/handoff.sh" "<you>" "<approved-name>"
> ```
>
> **DO:** Check the printed folder, starter commit and empty remote list. Inspect any partial local work before retrying; never overwrite or delete it.
>
> **DO:** In the Copilot app, choose Add project and pick the folder the script printed. Start a New session on `main`: Interactive, Auto → Balance.
>
> **SAY:** This new session can't see the quick chat, so I'll paste the whole outline into it.
>
> **CLOCK:** Hard stop 0:16. If the hand-off isn't done, switch to the pre-added rehearsal project at `00-idea`, say it's a rehearsal fallback, and match the outline identity to that repo.

<!-- /speaker-notes -->

<details>
<summary>More detail (not in the deck notes)</summary>

- `handoff.sh` drops the upstream issue sources in `.github/bootstrap-issues/`. Step 0 of the exercise opens only the exercise instructions issue.
- The saved outline fallback, `fallback/exercise-outline.md`, is a file, not a checkpoint branch. Save it during rehearsal. If you switch repos, update its title, repository name, and learner-copy header together.

</details>

## 0:16–0:27 · Phase II: bootstrap and one feedback loop (slide 10)

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 10 of 14** · Bootstrap: make the outline runnable · 0:16–0:27 · then switch to the project session

<!-- speaker-notes slide=10 -->

> **0:16–0:27 · Slide 10 of 14 · Bootstrap: make the outline runnable**
>
> **SAY:** Bootstrap builds in that local folder. It also owns creating the private repository and pushing the first revision, with separate permission for each. Publish won’t do that work later.
>
> **DO:** **SCREEN → Copilot app,** the new project session. Paste Prompt 2, replacing only `<paste the approved outline artifact>` with the whole outline block you copied:
>
> ```text
> @github-skills-orchestrator Phase I is approved. Use
> /github-skills-bootstrap with this outline artifact:
>
> <paste the approved outline artifact>
>
> Verify the build owner and directory before writing. Allow only my
> authenticated handle or an explicitly selected organization with verified
> creation rights and private visibility allowed. Never github, skills or
> another person. Stop on ambiguity, collisions or conflicting remotes.
> Save that artifact verbatim to .github/exercise-outline.md. Use its
> identity header for the README and Copy Exercise badge. Stop and ask if its
> repository name differs from this repo.
>
> Build exactly three graded steps plus the standard completion/review material.
> Preserve Tailspin's MIT LICENSE and credit github-samples/tailspin-toys in the
> README.
>
> Do not complete the learner tasks: leave the new TSDoc workshop section, the
> quality-reporting contract, and qa.agent.md for the learner to add. Inspect
> the existing starter files first so validation requires a meaningful learner
> change instead of passing the baseline.
>
> Step 0 opens the normal exercise instructions issue only; do not seed any
> other issues. Keep existing Tailspin workflows intact, but do not depend on
> their checks for exercise progression.
>
> Verify and pin skills/exercise-toolkit v0.9.3 for start-exercise.yml,
> find-exercise-issue.yml and finish-exercise.yml. Use the template's inline
> check_step_work with file-exists and skills/action-keyphrase-checker@v1
> (text-file and keyphrase from the outline). Report each result, fail on
> failure and gate the transition. No custom checks, app tests or installs.
> Leave semantics and frontmatter ungraded. Check learner push paths, the
> template guard and scoped permissions. Stop if a marker already matches.
>
> Build and validate locally. Show the diff, history, badge, target and
> outstanding risks. Ask before committing, creating the empty private
> remote or pushing. If I defer remote setup, record it as pending and
> return to Bootstrap before Publish. No remote writes yet.
> ```
>
> **DO:** Show `.github/exercise-outline.md`, the README and Copy Exercise badge, three step files, completion material and workflow chain. Compare the changed files to the outline. Approve a local commit only after inspecting its contents.
>
> **SAY:** Notice the learner's work stays unsolved. If the agent did the learner's work, every check would pass before anyone started. The Tailspin MIT license and credit stay in place.
>
> **CLOCK:** Wait three minutes at most. Hard stop 0:19: if the build isn't ready to inspect, switch to the rehearsal project's `02-bootstrapped` state and say: "This is the same small scope, built during rehearsal."
>
> **DO:** Show the next two approvals individually. Only send them for an intended new demo target after preflight. Skip both on rehearsal checkpoints or if remaining local. Replace `<demo-owner>/<approved-name>` with the approved owner and name. For an existing target, stop this new-repo flow; verify admin and push access and request separate reuse approval.
>
> ```text
> Bootstrap 2a: I approve creating only <demo-owner>/<approved-name> as an
> empty private repository for main, without initialization or automatic
> push. Confirm availability and rights first. Verify identity, private
> visibility, admin and push permissions. Disable Actions and enable template
> status; verify both. Report the repository ID and URL. Stop before pushing.
> ```
>
> **DO:** Match the repo ID, owner, visibility and protections to 2a. Review the files and history, then replace `<commit-sha>` with the full approved commit. If any check is uncertain, stop.
>
> ```text
> Bootstrap 2b: I approve connecting only the verified private target
> <demo-owner>/<approved-name> and pushing <commit-sha> to main once.
> Recheck its ID, template flag, disabled Actions, badge and branch filters
> first. Never force-push or replace unrelated remotes. Verify the remote
> default branch and SHA, enumerate all workflow pages and match the files.
> Disable each workflow by ID. Only after verifying every workflow is
> disabled_manually may you re-enable repository Actions on this new source.
> Recheck all states. If discovery is empty or incomplete, leave Actions off.
> Report any gaps. No testing, transfer, visibility change or publication.
> ```
>
> **DO:** Show saved smoke evidence only if it matches this revision and these checks. Otherwise open `fallback/learner-validation.md` and say: “This is an illustration, not an Actions run.” No live learner copy, test or cleanup.
>
> **SAY:** Imagine a push that adds a comment but not the required heading. The hint is: “Add TSDoc for exported functions to the repository instructions.” With that heading and the new rule, we expect Step 2 to open. Even a heading with no rule could pass; a person must still read it.
>
> **DO:** Gate 2, by 0:27. Accept the build only if its evidence supports acceptance:
>
> ```text
> I accept this build round. Do not make more changes. I will send the
> report-only review request next.
> ```
>
> **DO:** If the build has unresolved failures, don't accept it. Name the problems and switch to a verified rehearsal build, or explain the remaining prompts without sending them.
>
> **CLOCK:** Send Gate 2 by 0:27, then go to slide 11.

<!-- /speaker-notes -->

## 0:27–0:35 · Phase III: review, then one approved fix (slide 11)

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 11 of 14** · Feedback is a circuit. · 0:27–0:35 · then switch to the project session

<!-- speaker-notes slide=11 -->

> **0:27–0:35 · Slide 11 of 14 · Feedback is a circuit.**
>
> **SAY:** Phase III is review, and it's a loop: review, fix, review again. The review only reports; it changes nothing. Fixes happen only when I approve them, one at a time.
>
> **SAY:** Read it as a new teammate. Can I tell what to change, how to trigger the next step and what to do if it fails? Review separates Blocking, Important and Advisory findings.
>
> **SAY:** Live tests are off by default. They cost Actions minutes and need consent for a named private throwaway under your own handle, never the source or an organization. Record the source ID and approved scope in a manifest outside both repos before creation, then track actual artifacts. Ask before startup and each step.
>
> **SAY:** Smoke covers one welcome issue, Step 1 failure, feedback, success and the next step. A test push doesn’t prove startup from a template. Full testing continues through the recap and completion. Offer cleanup of recorded test artifacts only. Keep them unless the owner explicitly approves deletion. We do neither on stage.
>
> **DO:** **SCREEN → Copilot app,** same project session, same settings. Paste Prompt 3:
>
> ```text
> @github-skills-orchestrator Use /github-skills-review. Report
> findings without editing files. Do a learner pass. Classify findings as
> Blocking, Important or Advisory. No live tests, copies, writes or cleanup.
>
> Check the approved three-step scope, learner clarity and accessibility,
> workflow safety, and validation reliability. In particular:
> - The untouched starter must not already pass the three learner checks.
> - Inspect each file/phrase check, failure hint and transition. Explain
>   false positives such as a heading with no policy. Review meaning and
>   frontmatter manually. Distinguish expected from observed results.
> - Step 0 must open only the exercise instructions issue and create no other
>   issues.
> - No grade should depend on npm, an app build, browser tooling, or proof that
>   the learner used a local Copilot mode.
> - Repository-observable checks of written policies must not be described as
>   proof of model behavior.
>
> Prioritize actual release blockers and include evidence and untested risks. If
> no findings are supported, say so; do not invent a finding for the demo.
> ```
>
> **CLOCK:** Hard stop 0:30. If the live review isn't finished, use a matching saved review or the discussion prompts in `fallback/review-findings.md`. The included worksheet is not a completed review.
>
> **DO:** Prompt 3a is an optional visual pass within the same review time box. It previews the exercise content, not the Tailspin app, and does not replace workflow checks or fresh-copy testing. Skip it if time is tight:
>
> ```text
> Show the current exercise README.md and all .github/steps/*.md files in a
> browser canvas for a read-only learner-experience review.
>
> Render the full Markdown, not summaries or source code. Put the README first,
> then every numbered step in numeric order, then x-review.md. Include any
> other step Markdown files in the navigation. Label each page with its source
> path and provide a table of contents plus previous/next navigation. Preserve
> headings, ordered lists, code blocks, links, images, details blocks, and
> GitHub-style callouts so we can inspect readability and the learner journey.
> Clearly label unresolved template variables as an unrendered preview; do not
> invent their values or claim this is the live issue experience.
>
> Keep all exercise files unchanged. If a local preview needs generated files,
> use a temporary directory outside the repository and bind any server to
> loopback only. Do not upload private content to an external renderer.
> Do not run workflows, click Copy Exercise, create repositories, or publish.
> If a source file or browser canvas is unavailable, report it explicitly.
> ```
>
> **DO:** Check the README, each of the three steps, and the completion page in the canvas. Treat visual issues as findings, not permission to edit. If the preview cannot open promptly, inspect the source Markdown and continue within the existing hard stops.
>
> **DO:** Pick one real, supported finding, such as a weak check, a workflow collision, or a learner accessibility issue. Don't invent a defect for the demo. Point out that the review hasn't changed any files.
>
> **DO:** Prompt 3b approves a fix for that one finding. Replace `<finding-id>` with the finding you chose:
>
> ```text
> I approve a Bootstrap fix round for <finding-id> only. Apply the fix locally,
> run the relevant checks and show the diff. Do not commit or push. Stop for
> my build approval before running the review again.
> ```
>
> **DO:** Inspect the diff and checks. If continuing toward release, stay in Bootstrap. Approve the local commit separately. Confirm the existing source, protections and new commit ID before deciding on a separate push. The first push approval was for one revision only. If you stay local, you can still review the fix.
>
> **DO:** Accept the fix round only when satisfied, then ask for a fresh review:
>
> ```text
> I accept the fix round. Re-run the report-only review with the same criteria.
> Identify the revision and any uncommitted changes. Report whether it matches
> the source default branch or is local only. Do not change anything.
> ```
>
> **DO:** If no real finding exists, skip the fix. Show `fallback/fix-and-rereview.md` only if you have a matching rehearsal example. Otherwise explain the approval without sending it. Never sign off an illustrative review.
>
> **SAY:** This is the agent reviewing its own work, which isn't the same as an independent review. And report-only is an instruction; it doesn't take away the agent's edit permissions. If the same finding survives two rounds, stop and escalate to a person.
>
> **CLOCK:** Hard stop 0:35: start no more fix rounds. If needed, show the `03-reviewed` checkpoint and say what remains.
>
> **DO:** Before Gate 3, check which revision was reviewed. If the source changed since review, review the new revision first. If blockers remain, name them and stop. Otherwise sign off the review only:
>
> ```text
> No known release blockers remain. I sign off the reviewed build only.
> Stop here. This does not authorize a push, transfer or public release.
> ```
>
> **DO:** Only send Prompts 4 and 4b when the reviewed files match the pushed commit on the source default branch. If changes are local or you cannot confirm the match, discuss the prompts without sending them. To resume later, return to Bootstrap, approve the exact push separately, then repeat build approval, review and sign-off.

<!-- /speaker-notes -->

## 0:35–0:41 · Phase IV: readiness without publication (slide 12)

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 12 of 14** · Publish: prepare first. Authorize separately. · 0:35–0:41 · then switch to the project session

<!-- speaker-notes slide=12 -->

> **0:35–0:41 · Slide 12 of 14 · Publish: prepare first. Authorize separately.**
>
> **SAY:** Publish starts with an existing, pushed, reviewed repository. First prepare evidence, release notes, a launch checklist and known risks. Then pause. We won’t give Gate 4.
>
> **SAY:** Release-ready content isn't permission to publish it. Today we stop at that line.
>
> **DO:** **SCREEN → Copilot app,** same project session. Stay in Interactive; never Autopilot here, because the authorization gate has to stop for you. Paste Prompt 4, or show the saved `04-publish-ready` materials:
>
> ```text
> @github-skills-orchestrator Use /github-skills-publish for the
> approved three-step exercise. Read its identity from
> .github/exercise-outline.md. Verify the reviewed commit matches the source
> default branch and no reviewed changes are uncommitted. If the source is
> missing, different or unverified, stop and return to Bootstrap. After any
> new push, require build approval, re-review and sign-off. Plan only.
>
> Prepare a short readiness report: validation evidence, untested risks, a PR
> description, brief release notes, and a launch checklist. Clearly separate
> completed checks from required fresh-copy testing.
>
> Do not create or transfer repositories, change visibility, push, or publish.
> Stop at the authorization boundary.
> ```
>
> **DO:** Keep the output short: observed validation evidence, untested risks, PR description, release notes, and launch checklist. If you have the rehearsal's fresh learner-copy result, show it.
>
> **SAY:** Local checks alone don't prove the exercise works in a fresh copy on GitHub. That test is on the launch checklist.
>
> **DO:** Prompt 4b shows the publication plan. Replace `<demo-owner>/<approved-name>` with a real demo owner and the approved name, for example `<demo-owner>/copilot-app-cleared-for-takeoff`. Send it, show the plan, and do not authorize it:
>
> ```text
> Use /github-skills-publish to show, without executing, a plan for
> the existing private source <demo-owner>/<approved-name>. Recommend a
> private same-name transfer to skills. Show permission and collision checks,
> badge preparation, settings and maintainer handoff. Stop private.
> Compare transfer to another named organization, explicit public release
> in place outside skills, and staying private. If already private in skills,
> show read-only finalization only. No repository creation or initial push.
> Show the exact target, visibility, changes, commands and readiness blockers.
> Wait for separate explicit authorization. This message is not authorization to
> create, push, transfer, change settings, or publish.
> ```
>
> **SAY:** A transfer changes the owner. Going public in place changes visibility without changing the owner or name. A contribution to the GitHub Skills organization stays private for the maintainers. Keeping the repo private where it is requires no release.
>
> **SAY:** Our source is already protected as a template. That doesn’t make it public. The next decision belongs to its owner.
>
> **CLOCK:** Hard stop 0:38: show your rehearsal `fallback/publish-readiness.md` if available. Otherwise walk through Prompt 4b without sending it. End by 0:41.

<!-- /speaker-notes -->

## 0:41–0:45 · Recap: all five skills, without another build (slide 13)

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 13 of 14** · One workflow. Many learning experiences. · 0:41–0:45 · flip to the app only to show the recap prompt

<!-- speaker-notes slide=13 -->

> **0:41–0:45 · Slide 13 of 14 · One workflow. Many learning experiences.**
>
> **SAY:** That's all five skills and the one agent. The fifth skill, orchestrate, runs the same lifecycle with the same gates from one prompt. It's not a second agent. I won't run it; we just did every step by hand.
>
> **DO:** **SCREEN → Copilot app.** Show this prompt without sending it:
>
> ```text
> @github-skills-orchestrator Use /github-skills-orchestrate to
> coordinate the same three-step Tailspin quick-start. Read the approved outline
> from .github/exercise-outline.md. Ask before creation or push in Bootstrap.
> Stop after each build for approval; review
> without edits; request separate approval for fixes and any publication. Do not
> run live tests, clean up, expand scope or publish without separate consent.
> ```
>
> **DO:** **SCREEN → back to slide 13.**
>
> **SAY:** Four takeaways. Reuse the loop. Grade only what the workflow observes. Read the instructions as a learner. Keep people in charge of approvals.
>
> **SAY:** Same lifecycle, different content. An educator could teach a classroom coding convention; an enterprise could onboard teammates to a team policy. The outline and review skills work for other tutorials too; bootstrap targets the GitHub Skills format.
>
> **SAY:** A longer exercise could add filtering with tests, Plan and Autopilot practice, PRs and Agent Merge, MCP, or canvases. We won't demo those today.
>
> **SAY:** Keep the learner task small. Make success observable. Let the agent draft; keep humans at the decisions.
>
> **CLOCK:** Content ends at 0:45. The 0:45–0:50 buffer only absorbs overruns. If you don't need it, go to slide 14 and open Q&A.

<!-- /speaker-notes -->

<details>
<summary>More detail (not in the deck notes)</summary>

- SemVer and plugin CI describe plugin release hygiene. They don't guarantee that a generated exercise works; run and review it with a learner.
- Extensions and persona swaps are listed in [Extensions and persona swaps](#extensions-and-persona-swaps-discussion-only).

</details>

## 0:45–0:50 · Flex buffer

> [!IMPORTANT]
> 🖥️ **STAY ON SLIDE 13** if you're finishing a point, or **SHOW SLIDE 14** if you're on time · 0:45–0:50

This time absorbs overruns; it is not for new content. If a phase ran long, finish its point here. If you are on time, move to slide 14 and open Q&A at 0:45. Never start another build or fix round in the buffer.

## 0:50–1:00 · Protected Q&A (slide 14)

> [!IMPORTANT]
> 🖥️ **SHOW SLIDE 14 of 14** · Your next exercise starts here. · 0:50–1:00, or from 0:45 · leave it up until the end

<!-- speaker-notes slide=14 -->

> **0:50–1:00 · Slide 14 of 14 · Your next exercise starts here.**
>
> **SAY:** Your next exercise starts here. Bring an idea, and build a hands-on experience. Scan the QR or go to gh.io/gh-skills-builder: it opens the plugin's Awesome Copilot page, with one orchestrator and five Agent Skills.
>
> **SAY:** So: what could you turn into an exercise?
>
> **DO:** Leave this slide and its QR up through Q&A. If someone asks for the install command, paste it in the chat:
>
> ```bash
> copilot plugin install gh-skills-builder@awesome-copilot
> ```
>
> **DO:** If the room is quiet, seed a question. What can Actions observe? Why is review report-only? What authorization does publishing need? What would your audience practice?
>
> **CLOCK:** Q&A starts by 0:50, or at 0:45 if the buffer wasn't used. Don't troubleshoot individual installations or start another workflow. End at 1:00.

<!-- /speaker-notes -->

<details>
<summary>More detail (not in the deck notes)</summary>

- [gh.io/gh-skills-builder](https://gh.io/gh-skills-builder) resolves to the Awesome Copilot gh-skills-builder page, not directly to the source repository.

</details>

## Fallbacks and recovery

| Hard stop | Problem | Recovery |
| --- | --- | --- |
| 0:12 | Outline unfinished | Saved `fallback/exercise-outline.md`, a file rather than a branch; update identity as needed. |
| 0:16 | Hand-off unfinished | Rehearsal project `00-idea`; inspect partial command state before any retry. |
| 0:19 | Build not ready to inspect | Rehearsal `02-bootstrapped`; use matching evidence or label `fallback/learner-validation.md` as illustrative. |
| 0:30 | Review unfinished | `fallback/review-findings.md`; show one genuine rehearsal fix and re-review from `fallback/fix-and-rereview.md`. |
| 0:35 | Fix round still running | Stop; show `03-reviewed` and state what remains. |
| 0:38 | Readiness unfinished | `fallback/publish-readiness.md` and `04-publish-ready`; explain unresolved live risks. |
| Any | Network unavailable | Local clips, saved evidence, and Markdown; branches alone cannot demonstrate a new Actions run offline. |

Prepare `clips/phase-1.mp4` through `clips/phase-4.mp4`, about 60–90 seconds each, on the presenting laptop's local disk. Test-play each with the actual display and audio before the workshop. The outline fallback is a file; repo checkpoints are branches; reports and clips are separate saved artifacts, not guaranteed to exist because a branch exists. See the [fallback guide](fallback/README.md) and [clips guide](clips/README.md).

**If behind,** cut in this order: the show of hands, extra file browsing, the live fix round (show the saved before/after instead), and the live Prompt 4b run (describe the boundary instead). Keep the four phases and approval distinctions visible. Use the 0:45–0:50 buffer only for overruns, and start Q&A by 0:50 no matter what.

## Extensions and persona swaps (discussion only)

| Extension | What changes in a longer exercise |
| --- | --- |
| Filter games | Add feature implementation and behavioral tests, with its own issue and app prerequisites. |
| Plan and Autopilot | Practice local app modes; grade resulting artifacts, not unobservable mode usage. |
| PR and Agent Merge | Add a feature PR and separately authorized merge flow; inspect repository policies first. |
| MCP and canvases | Optional local exploration, not required for Actions grading. |
| Educator | Apply the same three artifact types to a classroom coding convention. |
| Maintainer | Teach contributor instructions, quality reporting, and review expectations. |
| Enterprise | Onboard a teammate to team-specific policies with explicit approval boundaries. |

## Appendix: hidden slide 15

Slide 15 is the original "LIVE WORKSHOP / 60 MINUTES" title slide. It is hidden in both decks and is not presented.

<!-- speaker-notes slide=15 -->

> **Hidden backup slide · not presented**
>
> This is the original title slide, kept as a backup. If slide 1 can't be used, unhide this slide in PowerPoint, move it to the front, and present it with the slide 1 notes.

<!-- /speaker-notes -->
