# Demo pre-stage checklist: Tailspin quick-start

Prepare the **three-step** Copilot customization exercise, not the former filtering lab. The presenter session is 60 minutes; the learner target is 30–60 minutes in one issue. The [run of show](run-of-show.md) has the hard stops, speaker notes and copyable prompts.

## Scope lock

- [ ] Exactly three graded steps: TSDoc repository instruction, evidence-based quality-checks reporting contract, and report-only QA agent.
- [ ] No required filtering, application changes, dependency installation, database, browser tests, feature PR/merge, or local-mode verification.
- [ ] Agent Merge, Plan/Autopilot, filtering, and MCP are discussion-only extensions. Prompt 3a is an optional read-only browser canvas preview for the presenter, not a graded learner task.
- [ ] `handoff.sh` imports Tailspin without its upstream issue sources (`.github/bootstrap-issues/`). Step 0 opens only the exercise instructions issue, not a separate feature issue.
- [ ] Do not reuse old five-step outline artifacts, checkpoint builds, review findings, or recordings as quick-start evidence.

## Rehearse the hand-off

- [ ] Confirm the presenting account can create the private demo repo and push workflow files. Check `gh auth status` and repository/org policy; request only the permissions actually needed.
- [ ] Clone this workshop repo to the presenting machine. In the Hand-off Authorization prompt, replace `<workshop-repo>` with the clone's absolute path; a quick chat has no working directory.
- [ ] Inspect `handoff.sh`. Both forms, including `--dry-run`, fetch Tailspin and commit locally. Use a fresh folder. Confirm `main`, a single commit and no remotes.
- [ ] Confirm the import preserves the Tailspin MIT license and expected instruction/skill files, and removes the upstream issue sources, issue-seeding and triage automation, and CODEOWNERS as documented.
- [ ] Replace the upstream README during Bootstrap. Review retained Tailspin workflows alongside the exercise workflows; do not let them run on the source.
- [ ] In **one quick chat**, rehearse Prompt 1, Gate 1, and **Hand-off Authorization**. Confirm actual agent/command availability and any approval UI. Do not promise a dialog that the current configuration does not show.
- [ ] Rehearse the terminal fallback. Inspect any partial local state before retrying. Do not repeat an in-flight command.
- [ ] Rehearse **Add project**, new session on `main`, Interactive / Auto → Balance, then pasting the full outline artifact into Prompt 2. Budget four minutes for the hand-off, not one.
- [ ] Keep the intended live repo name available. If it already exists, choose a fresh name and update the outline and commands; do not delete a repo as routine live setup.

## Build the rehearsal and fallback assets

- [ ] Stage a local rehearsal folder with the same script. Add it as a project. Verify the authenticated owner or explicitly selected organization; never `github`, `skills` or another person. Check organization creation and visibility policy; for reuse require explicit approval, admin and push rights.
- [ ] For a new target, rehearse Bootstrap 2a (approved empty private repo, no auto-push; verify ID, permissions, Actions off and template on), then 2b (approved commit on `main`). Check badge, branch, SHA and complete workflow inventory. Disable every source workflow by ID before restoring Actions. Leave Actions off on uncertainty. If local-only, defer Publish.
- [ ] Inspect the actual starter files before generating checks. Existing instructions or quality skill text must not accidentally satisfy the new learner criteria without a change.
- [ ] Run Prompts 1–4 against the three-step scope. Save the approved outline block, with title, `Repository name:`, and `Learner copy:`, as `fallback/exercise-outline.md` in your clone of this repo. This is a **file, not a branch**.
- [ ] Capture the following checkpoint branches in the rehearsal repo. Keep evidence files separately accessible; a branch alone does not preserve chat output or a live workflow result.

| Branch | State |
| --- | --- |
| `00-idea` | Tailspin starter commit; learner tasks not completed |
| `02-bootstrapped` | Approved outline, README/badge, three step files, completion material, exercise workflows and validators |
| `03-reviewed` | Reviewed three-step build; approved fix applied if there was a real finding |
| `04-publish-ready` | Reviewed build plus readiness materials; no implication that public release is authorized |

- [ ] Save `fallback/review-findings.md` with actual findings or an honest no-findings report. If a genuine finding is available, save the fix diff and re-review evidence as `fallback/fix-and-rereview.md`. Do not inject a defect to manufacture a live finding.
- [ ] If the fix stays local, re-review it and discuss Prompts 4 and 4b without sending them. To continue toward release, approve the new commit and push separately in Bootstrap. Repeat build approval, review and sign-off. Before sending either prompt, confirm the reviewed files match the source default branch with no uncommitted changes.
- [ ] Rehearse optional Prompt 3a: the browser canvas shows the full README, all numbered steps in numeric order, and completion material with working navigation and local images, without changing exercise files or uploading private content. Check that temporary preview files stay outside the repo and any server binds only to loopback. Leave the rehearsal project's canvas open as the fallback if the live one is unavailable or slow.
- [ ] Decide before presenting what Prompt 3a replaces. If it runs live, show the saved fix from `fallback/fix-and-rereview.md` instead of a live Prompt 3b fix round, so Phase III still ends by 0:35.
- [ ] For a pushed, reviewed revision, save `fallback/publish-readiness.md` with checks performed, risks, PR description, release notes, launch checklist, and unexecuted publication plan.
- [ ] Use the [illustrative feedback example](fallback/learner-validation.md) unless you have matching evidence. Keep private links, test manifests and logs outside this public repository. Never treat the prior custom-grader rehearsal as current.
- [ ] Optional rehearsal only: follow the [testing guide](https://github.com/arilivigni/gh-skills-builder/blob/v3.1.1/skills/github-skills-review/references/testing-guide.md). Confirm Actions costs, mode and a named private personal throwaway, never an organization or source. Record protected source ID and scope outside both repos before creation. Track actual artifacts. Get consent before startup and before each step.
- [ ] Record revision, trigger, one welcome issue, Step 1 negative example, feedback, correction and transition. A test-only trigger is not proof of template startup. Full mode also covers later steps, recap and completion. Offer cleanup only for recorded test artifacts; keep by default. Do not test or delete on stage.

## Validate the learner path before presenting

- [ ] Inspect toolkit `v0.9.3` start/find/finish and inline `check_step_work`. Only grade file presence and the specified keyphrase. No custom validators or app dependency installs.
- [ ] Compare the starter, a missing phrase and a matching phrase. Review the following requirements manually, including examples that contain the phrase but are wrong.
- [ ] Check that the completed step 1 convention is scoped to new/changed exported TypeScript functions, not arbitrary comments.
- [ ] Check that step 2 requires command, status, evidence, and reasons for failed/blocked checks, and never presents fabricated results as observed.
- [ ] Check step 3 frontmatter plus evidence reporting, asking before implementation changes, and no commits/PRs. Do not describe policy text as proof of actual model behavior.
- [ ] Check least-privilege permissions, event/path filters, and interactions with retained Tailspin workflows. Exercise progression must not require unrelated app CI to finish.
- [ ] Treat actual Copy Exercise startup as unverified unless separately observed. A local inspection or a scripted push is insufficient. Rehearse a plan only: private transfer to `skills`, another organization, public in place outside `skills`, or keep private.
- [ ] Check MIT attribution and README identity/badge consistency. Do not publish a template with the learner solutions already present.

## Time and recordings

- [ ] Run the exact 60-minute agenda with a stopwatch, including three-name selection, outline transfer, repo creation, Add project, one feedback example, review, and readiness. Content should finish by 0:45 in rehearsal, leaving the 0:45–0:50 buffer unused.
- [ ] Rehearse hard stops: outline 0:12, hand-off 0:16, build wait 0:19, review fallback 0:30, last fix round 0:35, readiness fallback 0:38, content end 0:45, Q&A 0:50.
- [ ] Record `clips/phase-1.mp4` through `clips/phase-4.mp4`, about 60–90 seconds each. Label rehearsal output and any speed-up honestly. Use the same small scope and app settings as the live run. Clips are git-ignored; keep them on local disk.
- [ ] If no genuine live finding exists, rehearse showing the saved before/after example rather than asking the reviewer to invent one. If there is no genuine saved finding either, explain the fix approval prompt without claiming a fix was needed.

## Day before

- [ ] Install/enable the plugin from [gh.io/gh-skills-builder](https://gh.io/gh-skills-builder). CLI: `copilot plugin install gh-skills-builder@awesome-copilot`; if necessary register `copilot plugin marketplace add github/awesome-copilot` first.
- [ ] Record and rehearse the installed release against the v3.1.1 walkthrough. Confirm the installed capabilities rather than assuming a marketplace entry is current.
- [ ] Confirm one agent and five skill commands: `/github-skills-orchestrate`, `/github-skills-outline`, `/github-skills-bootstrap`, `/github-skills-review`, `/github-skills-publish`. Rehearse actual app UI rather than assuming quick-chat tools or Auto tiers are available.
- [ ] Rehearse the install demonstration in at most 60 seconds, or plan to skip it. Attendees can install later; their setup is not a dependency for the presenter demo.
- [ ] Verify Interactive settings; prefer Auto → Intelligence for the quick chat and Auto → Balance for the project session, where available.
- [ ] Open [the presenter Bento deck](gh-skills-builder-workshop-dark.bento.html) locally and press **S** for notes. Check the slide 2 agenda and slide 14 QR code. The website slides omit speaker notes.
- [ ] Check the approval sequence before copying prompts: slide 9 [stages Tailspin locally](run-of-show.md#hand-off-authorization), slide 10 separates creation from the first push, and slide 12 starts from a pushed, reviewed repository. Never paste a hand-off prompt that authorizes creating a GitHub repository or pushing.
- [ ] Before presenting from either PowerPoint, confirm `python3 build/sync-notes.py --check` passes for both and the visible Bootstrap and Publish slides match Bento, ignoring Bento's phase tracker, which PowerPoint doesn't have. The notes check alone does not verify slide text.
- [ ] Keep the presenting machine's fonts/display setup and local backup artifacts ready; do not depend on downloading assets on stage.

## Day of: T-30 minutes

- [ ] Confirm auth, network, venue QR/link access, and backup connection. Do not expose tokens on screen.
- [ ] Share just the presenter Bento slide window. Keep speaker notes and the [run of show](run-of-show.md) on your own display. Use the copy buttons on GitHub for prompts.
- [ ] Start a fresh quick chat. Keep the pre-added rehearsal project available and a terminal ready as the command fallback.
- [ ] Open matching saved evidence or the labeled Step 1 illustration. Close all mutation and cleanup dialogs.
- [ ] Keep the rehearsal project's browser canvas open as the Prompt 3a fallback.
- [ ] Open all fallback Markdown files and verify they describe the three-step quick-start. Match identity headers when using a different repo.
- [ ] Copy all clips and reports to local disk, not a network/cloud-only location. Test-play every clip with the actual display/audio. If any is unavailable, choose the matching saved evidence beforehand; repo branches alone do not replace an offline Actions result.
- [ ] Enable Do Not Disturb, use readable editor/app font sizes, and hide unrelated windows.
- [ ] Put a visible timer at 0:00. End content by 0:45 and protect the 0:50 Q&A start.

## Safety and honesty

- Hand-off Authorization is local only. Bootstrap needs separate creation and push approvals.
- Public template publication, transfer, visibility changes, and merges are not authorized by a request to show their plan.
- Never claim generation succeeded, blockers were cleared, or fresh-copy tests passed without evidence.
- Stop live generation at the time boxes and disclose rehearsal fallbacks. Do not delete, overwrite, or force-switch a dirty live build to rescue the schedule.
