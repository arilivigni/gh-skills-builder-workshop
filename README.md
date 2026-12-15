# Turn Any Idea into a Hands-on GitHub Exercise

A presenter kit for a live, 60-minute introductory workshop on the [gh-skills-builder](https://gh.io/gh-skills-builder) plugin for GitHub Copilot.

[Workshop site, slides and prompts](https://arilivigni.github.io/gh-skills-builder-workshop/) · [Plugin README](https://github.com/arilivigni/gh-skills-builder#readme) · [Installation](https://github.com/arilivigni/gh-skills-builder#installation)

On stage, you turn an idea into *Copilot app Cleared for Takeoff* (working title), a small GitHub Skills exercise built on the [Tailspin Toys](https://github.com/github-samples/tailspin-toys) sample app. Along the way you show every part of the plugin: its one agent, `@github-skills-orchestrator`, and its five skills.

| | |
| --- | --- |
| **Format** | Presenter-led live walkthrough; the slides set the stage. Attendees watch and can repeat the prompts later. |
| **Audience** | Anyone who teaches, onboards, or shares technical knowledge: educators, open source maintainers, hackathon organizers, DevRel, startups, and enterprise enablement teams. |
| **Exercise design** | One issue, three steps and a 30–60-minute learner target. The presenter shows saved evidence or an illustration, not a live test or release. |
| **Timing** | 45 minutes of content, a 5-minute flex buffer, and 10 minutes of protected Q&A. |

## Agenda

| Time | Segment | Plugin feature | Slides |
| --- | --- | --- | --- |
| 0:00–0:06 | Set the stage | Plugin install, one agent and five skills | 1–8 |
| 0:06–0:12 | Phase I: outline and Gate 1 | `/github-skills-outline` | 9 |
| 0:12–0:16 | Hand-off Authorization | `handoff.sh` stages Tailspin locally | 9 |
| 0:16–0:27 | Phase II: build, remote setup and a feedback example | `/github-skills-bootstrap` | 10 |
| 0:27–0:35 | Phase III: report-only review and one approved fix | `/github-skills-review` | 11 |
| 0:35–0:41 | Phase IV: release readiness, no publication | `/github-skills-publish` | 12 |
| 0:41–0:45 | Recap | `/github-skills-orchestrate`, shown but not run | 13 |
| 0:45–0:50 | Flex buffer | Absorbs overruns; otherwise Q&A starts early | 13–14 |
| 0:50–1:00 | Protected Q&A | Plugin link and QR code | 14 |

Every live segment has a hard stop and a rehearsed fallback. The [run of show](run-of-show.md) is the authoritative timing; if anything else disagrees with it, follow the run of show.

## What learners build

The exercise teaches a new Tailspin teammate three Copilot customization habits. The workflow checks for a file and a required phrase. People review the meaning, preserved instructions and frontmatter. A phrase cannot prove model behavior.

1. Add a TSDoc convention to `.github/copilot-instructions.md`.
2. Give the existing `quality-checks` skill an evidence-based reporting format.
3. Create a report-only QA agent in `.github/agents/qa.agent.md`.

Filtering features, Plan and Autopilot practice, Agent Merge, and MCP are mentioned as extensions only. Phase III includes an optional read-only browser canvas prompt to preview the exercise README and all steps; it adds no learner requirement.

## Session flow and approvals

```mermaid
flowchart LR
  A["Quick chat<br/>Prompt 1 + Gate 1"] --> B["Local starter<br/>handoff.sh"]
  B --> C["Bootstrap: build locally<br/>2a: create / 2b: push"]
  C --> D["Prompt 3: review<br/>3b: approved fix"]
  D --> E["Prompt 4: readiness<br/>4b: publish plan, not run"]
```

Use one quick chat for the outline and the hand-off, then one project session for Phases II–IV. Each approval grants one thing:

| Approval | Grants | Side effect |
| --- | --- | --- |
| Gate 1 | Outline, title, name, checks, build owner and intended destination | None |
| Hand-off Authorization | One run of `handoff.sh` | Local starter commit only |
| Bootstrap 2a | Create the verified private target | Empty repository with Actions off and template status on |
| Bootstrap 2b | Push the inspected commit to `main` | Verify the revision and disable every source workflow before restoring Actions |
| Gate 2 | Acceptance of the build, before review | None |
| Fix round (Prompt 3b) | One targeted fix for a real finding | Edits in the authoring repo |
| Gate 3 | Sign-off on the reviewed revision with no known blockers | None |
| Gate 4 | A specific transfer or public release in place | **Never given on stage** |

Review is report-only. Return to Bootstrap for an approved fix. The initial push approval does not cover a new revision. Accept the new build and review it again. You can review local work, but only prepare a release when the reviewed files match the pushed revision.

Optional smoke or full tests consume Actions minutes and require separate consent for a private personal copy, startup and each step. Keep recorded test artifacts unless cleanup is explicitly authorized.

Publish needs an existing, pushed, reviewed repository. Recommend private same-name transfer to `skills` and stop private for maintainer handoff. Alternatively, name another organization, go public in place outside `skills`, or stay private. A plan does not authorize any of these operations.

## What's in this repository

| Path | Use it for |
| --- | --- |
| [`run-of-show.md`](run-of-show.md) | Everything you need on stage: agenda, slide cues, speaker notes, every prompt and command, hard stops, and fallbacks |
| [`demo-prestage-checklist.md`](demo-prestage-checklist.md) | Rehearsal, fallback preparation, and day-of checks |
| [`handoff.sh`](handoff.sh) | Imports the Tailspin starter into a new local folder |
| [`gh-skills-builder-workshop-dark.bento.html`](gh-skills-builder-workshop-dark.bento.html) | **Present from this file.** It has 14 v3.1.1 slides, a hidden backup title (15), and the speaker notes and prompts from the run of show. |
| `gh-skills-builder-workshop-light.pptx`<br>`gh-skills-builder-workshop-dark.pptx` | PowerPoint copies of the same 14 v3.1.1 slides and hidden backup title (15), with the speaker notes from the run of show. Present from the Bento deck unless you need PowerPoint; then run `python3 build/sync-notes.py --check` first. |
| [`site/`](site/index.html) | The public workshop website: install steps, agenda, scenario, every prompt with a copy button, the hand-off script, and the slides. See [Workshop website](#workshop-website). |
| [`visuals/`](visuals/slide-placement.md) | Slide artwork, the plugin QR code, and placement notes |
| [`fallback/`](fallback/README.md) | Illustrations and instructions for capturing your own rehearsal evidence |
| [`clips/`](clips/README.md) | Local-only fallback recordings (git-ignored) |
| [`build/`](build/README.md) | Scripts to rebuild, validate, and preview the decks and the website |
| [`.github/workflows/pages.yml`](.github/workflows/pages.yml) | Checks the website against `run-of-show.md` and publishes it to GitHub Pages |
| [`.github/workflows/decks.yml`](.github/workflows/decks.yml) | Checks that both PowerPoint decks match `run-of-show.md` and carry no legacy names or account metadata |

## Prepare

1. Install the plugin:

   ```bash
   copilot plugin install gh-skills-builder@awesome-copilot
   ```

   If the marketplace isn't registered yet, first run `copilot plugin marketplace add github/awesome-copilot`. Rehearse with gh-skills-builder **v3.1.1**. Confirm `@github-skills-orchestrator` and all five slash commands are available.
2. Clone this repository. The prompts refer to its absolute path as `<workshop-repo>`, because a quick chat has no working directory.
3. Work through the [pre-stage checklist](demo-prestage-checklist.md):
   - dry-run `handoff.sh`;
   - build the rehearsal project and its checkpoint branches;
   - save the fallback files;
   - record the clips.
4. Rehearse the whole session with a stopwatch. Content must end by 0:45.

## Deliver

- Present the [Bento deck](#the-bento-deck) with the current speaker notes.
- Follow the [run of show](run-of-show.md). It has every slide cue, speaker note, prompt, and command, so you don't need presenter view or any other file. View it on GitHub so each prompt has a copy button.
- Use **Interactive** mode throughout:
  - **Auto → Intelligence** for the outline quick chat;
  - **Auto → Balance** for the project session, if those controls are available.
- Respect the hard stops. If you fall behind, cut in the order listed in the run of show.
- Start Q&A by 0:50 no matter what.

## The hand-off script

```bash
<workshop-repo>/handoff.sh <owner> copilot-app-cleared-for-takeoff [parent-dir]
<workshop-repo>/handoff.sh --dry-run <owner> copilot-app-cleared-for-takeoff [parent-dir]
```

The script:

1. Creates a fresh local folder named for the exercise under `parent-dir` (default `~/src/workshop-demo`).
2. Imports a shallow copy of Tailspin Toys as one MIT-licensed starter commit.
3. Prints the folder to open on `main`. The owner argument is context only; there is no remote.

It leaves out:

- the upstream issue sources and the workflow that seeds them;
- the maintainer triage workflow;
- CODEOWNERS.

This avoids competing issue seeding. Verify that Step 0 opens exactly one exercise issue during an approved rehearsal.

Both forms, including the compatibility alias `--dry-run`, **write locally only**. Use Bash, Git with a commit identity, `rsync` and network access to fetch Tailspin. Use a fresh destination, not a folder containing earlier work.

Bootstrap verifies your authenticated handle or an explicitly permitted organization, never another person, `github` or `skills`. It checks permissions and private visibility policy before creation. For reuse, confirm identity, admin and push access first. If you defer the remote, return to Bootstrap before Publish.

## The Bento deck

`gh-skills-builder-workshop-dark.bento.html` is one self-contained HTML file: the Bento app, the slides, the images, and the fonts. It works offline, with no install. Reveal.js runs the presentation.

1. Open the file in Chrome or Edge, then present it.
2. Press <kbd>S</kbd> for the speaker view with notes, <kbd>F</kbd> to toggle full screen, and <kbd>Esc</kbd> to stop.
3. Advance with the arrow keys, a clicker, or a swipe. Clicking a slide does not advance it, and the on-screen arrows are hidden so they don't cover the slide.

The [Bento build](build/README.md#bento-deck) takes artwork from PowerPoint, slide text from `build/build-bento.py`, and speaker notes from the [run of show](run-of-show.md). Edit those sources rather than the generated HTML. The presenter deck is dark; the website offers both themes without speaker notes.

## Workshop website

[`site/`](site/index.html) is a static, single-page site for attendees: what the plugin is, how to install it, the agenda, the scenario, the approval gates, every prompt with a copy button, the hand-off script to download, the slides, and links to go further. It has no build step and no dependencies.

- **Preview it:** `python3 -m http.server --directory site 8000`, then open <http://localhost:8000>.
- **Publish it:** both the repository and site are public. With **GitHub Actions** as the Pages source, the [workflow](.github/workflows/pages.yml) checks site pull requests and deploys qualifying changes on `main`.
- **Keep it in sync:** the prompts and `site/downloads/handoff.sh` are copied from `run-of-show.md` and `handoff.sh` by `python3 build/sync-site.py`. The workflow fails if you forget.

The embedded slides are a read-only copy of the Bento deck, without speaker notes. The page's social preview image uses the absolute URL `https://arilivigni.github.io/gh-skills-builder-workshop/`; update `og:image` in `site/index.html` if the site moves.

### Light and dark themes

The header has a **System / Light / Dark** switch. **System** follows the visitor's operating system setting and is the default. The choice is saved in the browser, and the page, its artwork, and the embedded slides change together. Opening the slides in their own tab gives them their own switch at the top right, which appears when you move the pointer. The light slides use the colors and artwork of the light PowerPoint deck, and changing the theme keeps the current slide.

### Two-minute workshop trailer

The v3.1.1 trailer follows the Tailspin Toys exercise from local setup to release readiness. It shows why creating a repository, pushing the first revision and publishing each need separate approval. The website player starts on demand and includes Australian English AI narration, background music, English captions and an expandable transcript.

- [Watch the standalone MP4](site/assets/video/gh-skills-builder-workshop-trailer.mp4).
- Download [SRT captions](site/assets/video/gh-skills-builder-workshop-trailer.srt), [WebVTT captions](site/assets/video/gh-skills-builder-workshop-trailer.vtt), or the [transcript](site/assets/video/gh-skills-builder-workshop-trailer-transcript.txt).
- Read the [narration and visual credits](site/assets/video/credits.txt).

The embedded player, Open video link and Download MP4 link share one same-origin file. The website uses WebVTT to keep captions clear of the install command and approval prompts. For standalone playback, download the MP4 and matching SRT together. These assets deploy with `site/` after the PR is merged and the Pages workflow succeeds; a branch preview is not a live publication.

To replace the trailer, update the MP4, poster, captions, transcript, credits and `media-info.json` together under `site/assets/video/`, plus the inline transcript in `site/index.html`. Keep the video at 1920 × 1080, 30 fps, 120 seconds, H.264/AAC with fast start, and at most 40 MiB. Regenerate the media checksum/metadata from the actual output, not estimates. Keep model weights, source recordings, standalone music, license certificates and render intermediates out of this repository. Run the public-content and prompt-sync tests before publishing.

## Rebuilding the decks

Speaker notes come from [`run-of-show.md`](run-of-show.md). Regenerate the web outputs and check PowerPoint parity separately:

```bash
python3 build/sync-notes.py --check  # compare both PowerPoint decks without rewriting them
python3 build/build-bento.py  # Bento deck and website slides
python3 build/sync-site.py    # website prompts and handoff.sh copy
```

Slide 1 (the 2026 template title slide) and the hidden slide 15 were edited by hand after the last build. Rerunning `build/build-workshop-v2.py` overwrites them, so follow [`build/README.md`](build/README.md) before you rebuild. The GitHub presentation template the decks are built on is not included.

## Credits

- **gh-skills-builder plugin:** [arilivigni/gh-skills-builder](https://github.com/arilivigni/gh-skills-builder), listed at [gh.io/gh-skills-builder](https://gh.io/gh-skills-builder).
- **Tailspin Toys:** [github-samples/tailspin-toys](https://github.com/github-samples/tailspin-toys), MIT License. It is not included here. `handoff.sh` fetches it into your authoring repository, together with its license.
- **Scenario inspiration:** the [Dev Days Copilot app lab](https://github-samples.github.io/copilot-workshops/real-world-development/app/).
- **Slide artwork:** generated with Google Gemini.
- **Hubot Sans:** SIL Open Font License 1.1, bundled in `build/fonts/` with its license.
- **Mona Sans:** [github/mona-sans](https://github.com/github/mona-sans), SIL Open Font License 1.1, bundled in `site/assets/fonts/` with its license and embedded in the Bento deck.
- **Bento:** [bento.page](https://bento.page), MIT License. Its app is embedded in each `.bento.html` file.
- **Slide design:** the 2026 GitHub Presentation Template.
